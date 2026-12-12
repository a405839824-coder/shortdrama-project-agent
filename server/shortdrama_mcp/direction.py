"""Selective creative references and draft continuity checks, outside formal production."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, StringConstraints, field_validator

from .continuity import state_equal


SKILLS = Path(__file__).resolve().parents[2] / "skills"
VFX_ROOT = SKILLS / "battle-vfx-director" / "library"
CAMERA = {
    "entrance": "character_entrance_camera",
    "camera": "camera_position_and_movement",
    "continuity": "shot_to_shot_continuity",
}
ShortText = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=96)]
Observation = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=512)]
ModuleId = Annotated[str, StringConstraints(pattern=r"^[a-z][a-z0-9-]{0,79}$")]
UNKNOWN_VALUES = {
    "unknown", "not_verified", "unverified", "未知", "待核", "待确认", "待核验",
    "待验证", "待核实", "待核对", "未核实", "未核验", "未验证", "不详", "?", "？",
}


class ShotBoundary(BaseModel):
    model_config = ConfigDict(extra="forbid")

    shot_id: ShortText
    scene_id: ShortText
    episode_id: ShortText | None = None
    start: dict[ShortText, Observation] = Field(default_factory=dict, max_length=32)
    end: dict[ShortText, Observation] = Field(default_factory=dict, max_length=32)
    transition_explanation: Observation | None = None

    @field_validator("start", "end", mode="before")
    @classmethod
    def unique_state_keys(cls, value):
        if isinstance(value, dict) and len({str(key).strip() for key in value}) != len(value):
            raise ValueError("direction: duplicate state key after trimming")
        return value


def _missing(value: str | None) -> bool:
    return value is None or value.casefold() in UNKNOWN_VALUES


class DirectionRequest(BaseModel):
    """An empty request lists topics. Send only the relevant cut or guide IDs."""

    model_config = ConfigDict(extra="forbid")

    camera_topics: list[Literal["entrance", "camera", "continuity"]] = Field(
        default_factory=list, max_length=3
    )
    vfx_task: ShortText | None = None
    vfx_modules: list[ModuleId] = Field(default_factory=list, max_length=5)
    shots: list[ShotBoundary] | None = Field(default=None, min_length=2, max_length=64)


def _cut_observations(shots: list[ShotBoundary]) -> list[dict]:
    if len({(s.episode_id, s.shot_id) for s in shots}) != len(shots):
        raise ValueError("direction: duplicate shot_id within an episode")
    if len({s.episode_id is None for s in shots}) > 1:
        raise ValueError("direction: supply episode_id consistently across the sequence")
    observations = []
    for left, right in zip(shots, shots[1:]):
        pair = {"from": left.shot_id, "to": right.shot_id}
        if left.episode_id is not None:
            pair.update(from_episode=left.episode_id, to_episode=right.episode_id)
        if left.episode_id != right.episode_id or left.scene_id != right.scene_id:
            pair["boundary"] = "episode_cut" if left.episode_id != right.episode_id else "scene_cut"
            pair["status"] = "missing_transition" if _missing(right.transition_explanation) else "review_transition"
        else:
            missing = []
            differences = []
            for key in sorted(left.end.keys() | right.start.keys()):
                outgoing, incoming = left.end.get(key), right.start.get(key)
                if _missing(outgoing) or _missing(incoming):
                    missing.append(key)
                elif not state_equal(outgoing, incoming):
                    differences.append(key)
            status = "matching_declared_state"
            if not left.end or missing:
                status = "insufficient_evidence"
            if differences:
                status = "review_difference"
            pair.update(boundary="same_scene", status=status, changed=differences, missing=missing)
        observations.append(pair)
    return observations


def _guide(path: Path, guide_id: str, expected: str | None = None) -> dict:
    text = path.read_text(encoding="utf-8")
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    if expected is not None and digest != expected:
        raise ValueError(f"direction: stale module fingerprint for {guide_id}")
    return {"id": guide_id, "sha256": digest, "text": text}


def direction_preview(request: DirectionRequest, selection: dict | None) -> dict:
    """Resolve bundled references only. Never freeze a plan, run a render or issue a receipt."""
    result = {"scope": "creative_reference", "formal_delivery_ready": False,
              "media_verification": "not_verified", "continuous_camera_replay": "not_supported"}
    if request.shots:
        result["cuts"] = _cut_observations(request.shots)
    if request.camera_topics:
        root = SKILLS / "storyboard-camera-direction" / "references"
        result["camera"] = [
            _guide(root / f"{CAMERA[topic]}.md", topic)
            for topic in dict.fromkeys(request.camera_topics)
        ]
    wants_vfx = bool(request.vfx_task or request.vfx_modules)
    catalog = not (request.camera_topics or request.shots or wants_vfx)
    if catalog:
        result["camera_topics"] = list(CAMERA)
        result["vfx_requires"] = {"prompt_library_id": "animation", "prompt_variant": "3d"}
    if not selection or (selection["library_id"], selection["variant"]) != ("animation", "3d"):
        if wants_vfx:
            raise ValueError("direction: 3D VFX requires explicit animation / 3d")
        return result
    if not (catalog or wants_vfx):
        return result
    index = json.loads((VFX_ROOT / "library.json").read_text(encoding="utf-8"))
    modules = {entry["module_id"]: entry for entry in index["modules"]}
    routes = index["task_routes"]
    result["vfx_revision"] = index["revision"]
    if catalog:
        result["vfx_tasks"] = routes
        result["vfx_modules"] = {key: entry["use_when"] for key, entry in modules.items()}
        return result
    if request.vfx_task and request.vfx_task not in routes:
        raise ValueError("direction: unknown vfx_task, use direction={} to read the catalog")
    wanted = dict.fromkeys([*index["read_first"], *routes.get(request.vfx_task, []),
                            *request.vfx_modules])
    guides = []
    for key in wanted:
        entry = modules.get(key)
        if not entry or entry["path"] != f"modules/{key}.md":
            raise ValueError(f"direction: unregistered VFX module {key}")
        guides.append(_guide(VFX_ROOT / entry["path"], key, entry["sha256"]))
    result["vfx"] = guides
    return result
