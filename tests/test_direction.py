"""Exercise the same MCP request shape used by connected storyboard clients."""
import asyncio
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

from mcp.server.mcpserver.exceptions import ToolError

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "server"), str(ROOT / "tests")]

from shortdrama_mcp import direction
from shortdrama_mcp.tool_audit import result_metadata


class DirectionTests(unittest.TestCase):
    def setUp(self):
        from test_v055_quality_migration import V055QualityAndMigrationTests

        self.fixture = V055QualityAndMigrationTests()
        self.fixture.setUp()
        self.addCleanup(self.fixture.tearDown)

    def query(self, request, **extra):
        response = asyncio.run(self.fixture.server.call_tool(
            "get_agent_status", {"direction": request, **extra}
        ))
        self.assertFalse(response.is_error, response.content)
        self.assertEqual(response.structured_content["status"], "reference_only")
        self.assertEqual(result_metadata(response, "get_agent_status")["business_status"], "reference_only")
        data = response.structured_content["data"]
        self.assertEqual(set(data), {"plugin_version", "direction"})
        self.assertFalse(data["direction"]["formal_delivery_ready"])
        return data["direction"]

    def test_camera_and_effects_retrieve_only_requested_material(self):
        store = self.fixture.service.store
        before = store.list_projects(self.fixture.namespace)
        camera = self.query({"camera_topics": ["entrance", "camera", "entrance"]})
        self.assertEqual([m["id"] for m in camera["camera"]], ["entrance", "camera"])
        self.assertNotIn("vfx", camera)
        self.assertNotIn("vfx_modules", self.query({}))
        style = {"prompt_library_id": "animation", "prompt_variant": "3d"}
        catalog = self.query({}, **style)
        selected = self.query({"camera_topics": ["continuity"], "vfx_task": "多人攻防与合击",
                               "vfx_modules": ["novel-adaptation"]}, **style)
        self.assertEqual([m["id"] for m in selected["camera"]], ["continuity"])
        wanted = ["novel-adaptation", *catalog["vfx_tasks"]["多人攻防与合击"]]
        self.assertEqual([m["id"] for m in selected["vfx"]], list(dict.fromkeys(wanted)))
        self.assertEqual(selected["media_verification"], "not_verified")
        self.assertEqual(store.list_projects(self.fixture.namespace), before)

    def test_style_scope_and_unknown_requests(self):
        args = {"vfx_modules": ["living-fire"]}
        for style in ({}, {"prompt_library_id": "animation", "prompt_variant": "2d"},
                      {"prompt_library_id": "photorealistic", "prompt_variant": "live_action_look"}):
            with self.subTest(style=style), self.assertRaises(ToolError):
                self.query(args, **style)
        for invalid in ({"vfx_modules": ["../review"]}, {"vfx_modules": ["absent"]},
                        {"camera_topics": ["other"]}, {"vfx_task": "无此任务"}, {"shots": []}):
            with self.subTest(invalid=invalid), self.assertRaises(ToolError):
                self.query(invalid, prompt_library_id="animation", prompt_variant="3d")
        with self.assertRaises(ToolError):
            self.query({}, full_self_test=True)
        with self.assertRaises(ToolError):
            self.query({}, project_id=self.fixture._project("隔离查询"))

    def test_every_effect_has_a_route_and_a_verified_file(self):
        index = json.loads((direction.VFX_ROOT / "library.json").read_text(encoding="utf-8"))
        selection = {"library_id": "animation", "variant": "3d"}
        ids = [m["module_id"] for m in index["modules"]]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue(all(v is None for v in index["defaults"].values()))
        covered = set()
        for task in index["task_routes"]:
            preview = direction.direction_preview(direction.DirectionRequest(vfx_task=task), selection)
            for module in preview["vfx"]:
                covered.add(module["id"])
                self.assertTrue(module["text"].strip())
        self.assertEqual(covered, set(ids))
        with patch.object(direction.hashlib, "sha256") as checksum:
            checksum.return_value.hexdigest.return_value = "stale"
            with self.assertRaisesRegex(ValueError, "stale module"):
                direction.direction_preview(direction.DirectionRequest(vfx_modules=["review"]), selection)

    def test_continuity_does_not_award_pass_for_missing_or_cross_scene_states(self):
        shots = [
            {"scene_id": "a", "shot_id": "1", "end": {"门": "已打开", "信": "甲", "雾": "渐散"}},
            {"scene_id": "a", "shot_id": "2", "start": {"门": "开着", "信": "乙", "雾": "未知"}},
            {"scene_id": "a", "shot_id": "3", "end": {"回声": "衰减"}},
            {"scene_id": "a", "shot_id": "4", "start": {"回声": "衰减"}},
            {"scene_id": "b", "shot_id": "5"},
            {"scene_id": "c", "shot_id": "6", "transition_explanation": "翌日回到门前"},
        ]
        cuts = self.query({"shots": shots})["cuts"]
        self.assertEqual(len(cuts), len(shots) - 1)
        self.assertEqual(cuts[0]["changed"], ["信"])
        self.assertEqual(cuts[0]["missing"], ["雾"])
        self.assertEqual([c["status"] for c in cuts], [
            "review_difference", "insufficient_evidence", "matching_declared_state",
            "missing_transition", "review_transition"])
        with self.assertRaises(ToolError):
            self.query({"shots": [shots[0], shots[0]]})
        episodes = [dict(shots[0], episode_id=ep) for ep in ["01", "02"]]
        self.assertEqual(self.query({"shots": episodes})["cuts"][0]["boundary"], "episode_cut")
        with self.assertRaises(ToolError):
            self.query({"shots": [shots[1], episodes[1]]})

    def test_normalized_keys_and_unknown_values_cannot_hide_missing_evidence(self):
        left = {"scene_id": "a", "shot_id": "1", "end": {"持物": "甲", "持物 ": "乙"}}
        right = {"scene_id": "a", "shot_id": "2", "start": {"持物": "乙"}}
        with self.assertRaises(ToolError):
            self.query({"shots": [left, right]})
        left["end"] = right["start"] = {"持物": "未核验", "雾": "未验证"}
        cut = self.query({"shots": [left, right]})["cuts"][0]
        self.assertEqual(cut["status"], "insufficient_evidence")
        self.assertEqual(cut["missing"], ["持物", "雾"])
        right.update(scene_id="b", transition_explanation="待核对")
        self.assertEqual(self.query({"shots": [left, right]})["cuts"][0]["status"], "missing_transition")
