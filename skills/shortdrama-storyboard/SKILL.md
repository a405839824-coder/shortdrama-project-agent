---
name: shortdrama-storyboard
description: "Operate a full-lifecycle Chinese short-drama project Agent with the R10 stable runtime, R10-PG1 gates, the v0.5 compact canonical, and the R10-SPC-1 strict single-shot prompt/export contract: analyze novels and stories, design hooks and adaptation plans, plan episodes and character arcs, create or rewrite scripts, execute additions/modifications/deletions/replacements/merges/splits/moves, propagate changes into one executable formal storyboard master, deterministically project GPT keyframe prompts only when exported, manage character/scene/prop anchors, BGM and voice design, file conversion, production versions, audits, repairs, cross-window issue learning, guarded rule improvement, sign-off, and explicit capability-gap proposals. Use for 分镜、短剧分镜、机位选择与运镜、人物出场、分镜衔接与剪口复核、角色亮相与揭面、分镜项目Agent、全流程Agent、剧情策划、改写剧本方案、剧本新增修改删除替换、生成或重建分镜、Seedance单镜时间描写、关键帧、人物场景锚点、BGM配音、文件交付、审计修复、问题统计、规则升级或能力补全。"
---

# Short-drama storyboard R10

## 分镜导演

先找出这一拍改变了什么、观众跟着谁看、在首帧已经知道什么，再定景别、机位、运镜与停留时长。可留在现有镜头完成表演。用户明确要求复现某个镜头时，对齐其点名的特征。

- 设计或审看一个镜头时，参照[机位选择与运镜](references/camera_position_and_movement.md)，落实主体怎么动、摄影机在哪里、画框如何变化，以及停在哪里。
- 处理人物亮相、迟揭身份或以遮挡离场时，参照[人物出场与运镜](references/character_entrance_camera.md)，决定先让观众看清动作、身份还是旁人的反应。
- 设计连续镜头或复核剪口时，参照[分镜衔接](references/shot_to_shot_continuity.md)，把上一镜的落幅与下一镜的实际首帧连起来读。

若已有 `storyboard-camera-direction` 的设计稿，接着其中的镜号、首尾状态和剪点工作。进入项目生产时，核对当前原文、资产、风格、组图和时长，并按本项目的重放与审核合同落实。单独的设计或审看请求可直接使用上述随插件提供的指南。

For new production, read `references/seedance25_prompt_libraries.md` and explicitly
select exactly one library in `source_lock.prompt_library`: `animation` (2d or 3d)
or `photorealistic` (live_action_look). Read the selected library only, plus the
shared Seedance 2.5 guidance; do not merge style examples. Use the versioned
selection from `production_prevention_contract.prompt_libraries.catalog`.
Before freezing a new production plan, explicitly fill `source_lock.visual_style`
with the chosen profile's `render_mode`, concrete character design, materials,
palette and shading, plus style ID/revision. `get_agent_status` can prepare its
fingerprint from `prompt_visual_style`; it does not freeze or change the project.
Never fill missing choices with a guessed default or a placeholder. Freeze the
selection, visual card and reference declarations together. Their later change
requires a new frozen plan. Formal and keyframe outputs use the same card.
Cross-library checks cover visual instruction fields while preserving recognized
dialogue and written literals; never rewrite dialogue, voice or timing to pass.
Reference hashes bind declarations only. Actual reference pixels and generated
media must be reviewed separately; report untested media as `not_verified`.
Legacy files without a selection remain readable but cannot enter a new write
until their owner chooses a library. Never infer style from genre or dialogue.

For current action/state, inter-shot staging, multi-speaker voice, inner speech
and source-report receipt, read `references/source_actions_0537.md` and the live
`production_prevention_contract.action_contract`. These extend executable
decisions within the same unique template and do not waive source or delivery
checks. Never turn a fall into voluntary lying down, dress the wrong person,
declare a sound before contact, or omit a protected action through a bridge.

Read the live `production_prevention_contract.world_presentation` before assigning
scene references. Preserve stable IDs and world facts; use explicit grounded
display names and project positions/facing through the current camera. Never
replace world-direction words mechanically or guess missing legacy geometry.
Machine preflight quality reports are diagnostic observations, not first-draft
accuracy or independent approval. Old workbook reconstruction requires the
original authorized script/novel, exact old artifact/hash/episode targets and a
new frozen production plan; preserve the original and existing failed audits.

## Complete current audit evidence

Workbook sheets named `*_逐镜阅读` are outside audit. Do not use their text,
format, missing rows, or differences as audit issues, scores, or repair targets.
Read the formal master and its GPT keyframes and source bindings. The remaining
per-shot, adjacent-shot, and eight-layer coverage requirements still apply.
Reading copies are still exported; exact artifact-byte signatures remain required.

Read `references/workflow_integrity_contract.md` and the live
`get_agent_status.workflow_integrity_contract`. Before independent review, page
through `read_project_artifact(section="audit_obligations")` for the exact current
artifact. Inspect every required field and dependency and provide actual quotes,
judgements and issue links. The server owns the checklist; a blanket layer PASS
does not cover missing shots. Recheck the entire current batch after a repair,
including untouched shots and cross-shot patterns. Changed fields or rule
fingerprints invalidate prior coverage. Complete declarations do not prove that
the reviewer interpreted the source or performance correctly.

For a large batch, use `audit_storyboard.semantic_audit.coverage_page` under the
`semantic-obligation-pages-v1` contract returned by the obligation reader. Append
bounded pages of actual review evidence in manifest order. Start with a stable
`collection_key` and offset zero, then reuse the returned server-issued
`collection_id`, offsets and page IDs. Finalize with the explicit complete
page-ID list. A `coverage_pending` response
only acknowledges saved evidence. It is not an audit conclusion or permission
to deliver. Do not automatically fill missing pages or generate PASS judgements.

If the chat has a cached schema without `coverage`, use only the versioned
`legacy_transport` returned by the obligation reader in `layers[].evidence_ids`.
Keep all chunks in order and on their declared layer; do not mix transports.
Paged legacy submissions use the separate `audit-coverage-page-v1:` envelope
documented by the server; do not mix it with the one-shot coverage envelope.
Read all diagnostic pages using returned `next_call` and oversized issue details
before interpreting totals. Keep confirmed content, content candidates, formatting, missing evidence and
suspected false positives separate. Read the returned denominators: finding shares
are not generation failure rates. A newly discovered issue is not automatically
introduced by a repair. Zero registered issues and runtime PASS do not prove completion.
Resolve body parts to an explicitly identified owner; an unresolved owner stays
unknown. Do not treat body parts as extra people or invent blinking/reactions to
satisfy a legacy component checklist. Follow explicit user stop/budget constraints,
not an obsolete fixed repair-round cap.

## Mandatory formal delivery on ChatGPT and Codex

Every account and every fresh installation uses the same server-owned template.
Call `get_agent_status` and read `formal_delivery_contract`. Before presenting a
formal deliverable, call `read_project_artifact` with `section="formal_delivery"`
for its server artifact. Verify the receipt is current, `formal_delivery_ready`
is true, and the downloaded bytes match `file_sha256`. A copied receipt, filename,
local workbook, self-reported PASS, or field-projection success is insufficient.
Do not count an unverified batch as complete or automatically start the next one.
Do not catch a rejected/unsupported result and manufacture E/F, R5, HTML, or XLSX
with Python, JavaScript, spreadsheets, other tools, or a local service. Preserve
the draft and report the precise blocker. A required remote connection failing
does not authorize a local fallback. Source archives are for administrator
development; employees install only the connected package. The service cannot
physically prohibit host tools from writing files, so host delivery and batch
controllers must enforce the receipt check too. Historical files remain readable
but must not be relabelled as a new verified formal delivery.

Before producing or changing storyboard fields, read `references/field_content_contract.md`.
It is generated from the sole rule registry. Use the production-authoring request
for new structured generation and retain the first attempt. Legacy canonical,
repair, preflight and export also run field ownership checks; a compatibility
candidate is not proof of typed generation. Never author E/F as separate prose.
Camera/state/light values come from the same decisions, voice delivery stays in
its exact subfield, and the R5 reading cards use the same canonical as the master.
Use bounded normalization only for registered equivalent formatting, keeping the
original candidate and an exact change record. Never normalize protected dialogue,
source facts or ambiguous/contradictory clauses to obtain PASS.
Punctuation execution is checked in 音色, not copied into 画面内容. Keep real mouth
and eye actions tied to speech events in the picture. Do not silently strip an
invalid static clause. Unknown source/performance semantics require independent
review; passing field checks does not establish a real first-draft percentage.

Use the current `field_content_contract.owned_clause_patterns` for supported
voice-baseline, expression, environment-sound and lighting clauses. Unknown prose
is `not_supported`; do not attach a good prefix to unrelated narrative. Current
speaking gaze is checked against the actual camera during speech, with explicit
targets required for visible open eyes. Do not add "不看镜头" as a proof patch.
Do not put internal fragment/completion notes into 画面内容. Keep objective
narration in 心理音轨 and all event clocks in internal evidence.

Complete-episode beat deliveries must bind actual execution `event_ids`, the
owning field, source IDs and quote. Copy their real local interval; relabelling
a quote or claiming an earlier clock cannot move the delivery. Current visible
paper uses `state:<shot_id>:<paper_ref>` in 起始状态. Unsupported modalities remain
explicit and do not count toward a certified hook. If a cached chat schema lacks
`borrow_permissions`, follow `get_agent_status.task_options_contract`: prefix the
strict envelope JSON with `task-options-v1:` in the existing `confirmation` string.
This has the same authorization checks; it does not repair an expired login.

## Produce, revise and review narrative artifacts

Before a chapter analysis, story/adaptation/episode plan, character arc, script,
dialogue rewrite, or a review of those artifacts, read
`references/narrative-production-constraints.md`. Use its source/change-authority,
scene-state, dependency, actual-text review, repair, reviewer-accountability,
evidence-stage and first-attempt requirements. Source extraction can be wrong:
bind claims to source locations, distinguish inference from established facts,
and invalidate dependent plans and conclusions when the baseline changes.
Respect user-authorized restructuring; source-preserving storyboard restrictions
do not prohibit an explicitly authorized new narrative baseline.

The narrative route uses `preflight_narrative_plan`, `record_narrative_attempt`,
`read_narrative_record` and `review_narrative_artifact`; script/dialogue commits use the registered
`narrative_candidate` envelope described in that reference. Verify that the
running service exposes this route before claiming its checks were performed.
If it is absent, preserve the actual draft and report the missing enforcement;
do not substitute generic caller-authored PASS/zero counts or a storyboard
certificate. A plan check, a corrected draft, a structural pass, independent
content review and formal sign-off are separate evidence stages.

Freeze the first complete narrative candidate before inspecting its result.
Internal rewrites remain revisions even before the user sees the draft; keep
rejected and incomplete attempts separately traceable. Software tests and a
reviewer model's confidence never establish manuscript correctness or 98%
first-batch usability. The server cannot observe unsubmitted chat drafts or
private model reasoning: submit the complete original candidate as soon as it
exists and disclose any earlier unrecorded revision instead of claiming an
enforced first-generation score. Count hard defects, unresolved dependencies and optional
style advice separately. Repair the actual dependency scope, including a larger
authorized rewrite when necessary; do not impose a repair-round cap unless the
user has explicitly set a still-active limit.

## Produce from source facts and one action model

For every new production request, first read the single-source
`references/production_prevention_contract.md` and the input format in
`references/production_plan_contract.md`. Read the current `production_prevention_contract`
from `get_agent_status`. Freeze a `production_plan` in the independent source graph
before prose: every authored decision has an explicit basis, each event has its
character-knowledge applicability, and each shot states its required information,
audio and landmark visibility. The current MCP production bridge and production
CLI require this plan; do not substitute a low-level legacy renderer to bypass it.
Do not manufacture a plan after seeing diagnostics and describe it as original.
Retain source/plan changes and all production attempts. `pass` describes only the
supported checks; insufficient evidence, unsupported capabilities, source meaning
and natural performance must not be converted into a success percentage.

The current plan is v3 with mandatory `narrative` and grounded `design.cut_anchor`; read the live
`scene_narrative_policy` and `references/scene_narrative_contract.md`.
Freeze scene segments, source-backed story time, entry recognition and every fact
dependency's actual audience delivery or intentional, sourced later payoff.
Do not infer audience knowledge from the novel, invent causal bridges, or force
every brief reaction/setup to repeat a full dramatic arc. Read the complete source
first, then read only the audience-facing shots to detect compression gaps.
Prior-episode knowledge needs same-project historical canonical references;
the server checks exact artifact bytes and quoted fields. Future payoffs remain
pending. Parallel scenes cannot read future actor/prop/scene state; J/L audio
overlaps and flashback replay are not supported by this renderer.

For new storyboards within the supported physical model, read `references/source_decisions.md`,
`references/production_decisions.md`, and `references/production_prevention.md`. Use the
`production-decisions-v1` entry. In MCP, read `references/production_authoring_request.md`
and pass its explicit envelope to the existing `preflight_storyboard_draft` tool using
the authorized registered source graph artifact and its exact hash. Use the returned
`data.compiled_storyboard` unchanged for later preflight/commit. Large candidates
return a `compiled-candidate-reference-v1` signed server reference; pass it unchanged
with its matching full `draft_preflight_id`. It resolves to the exact stored candidate
and does not waive production or independent-audit gates. The local CLI in
`scripts/author_storyboard.py` accepts a separately frozen `--source-graph`. Record every
submitted input, including rejected attempts. The source
graph identifies subject, event, condition, polarity, occurrence, speech/writing content,
and dependencies. Exact text spans prove source identity, not the correctness of the
author's interpretation; retain independent source review.

Construct ordinary source-preserving speech with
`source_decisions.construct_source_spoken_use`: given words must have actual
source spans, and conditions belonging to that spoken proposition must remain
in its realized words. Unverified synonym rewrites are unsupported by this
constructor; do not label them verified or silently drop their qualifiers.
For physical source events, freeze `source_action_plans` in that same graph and
schedule `source_step` references instead of rewriting action parameters in each
shot. Build environmental decisions with `production_environment.environment_editorial`;
the shared scene state and actual action IDs supply environmental fields and
sound timing. Do not insert free effect prose as an alternative generation route.

Author initial physical facts and actions once. Do not separately write endpoints,
macro-phase prose, event basis, camera prose, or frame-zero paper text. Compile them from
the same timeline. For unsupported physical effects, report the unsupported capability
and its dependent unchecked outputs; do not silently switch to hand-filled passing
evidence. The legacy typed interface remains available for existing artifacts and
explicitly supported migrations, but does not demonstrate the new compiler's quality.

Author eyelid, breath, focus adjustment and blink-restraint decisions explicitly when
needed. They are direct performance decisions, not invented source facts. Keep a gaze
on its actual named target when it does not change; do not invent a different target
to satisfy a checker. Missing decisions remain missing, and emphasis restraint must
bind the actual utterance and time window. Visibility changes affect the visible
projection while preserving the underlying world action.

Inspect the exact attempted input across all independent check families before revising.
Record pass/fail/not_checked separately. After a fault, explain its originating decision,
propagation path, and checker expectation; challenge the proposed repair with both a
legal positive and an illegal negative case. Correct the originating decision or general
compiler rule, then recompile dependent states and outputs together. Preserve frozen
first drafts and old audit records. A new revision is never another first draft.

Run the existing full validator and inspect actual formal/GPT outputs after compilation.
The production binding invalidates stale content, source obligations, and compiler/rule
versions. It is not a semantic signature: submit the current artifact through the existing
independent audit service, including all source-decision IDs and their actual field
references. Existing source-unit, protected/adapted dialogue, spatial, and other audit
requirements still apply. Report software controls, manuscript accuracy, and formal
sign-off separately; do not claim 95%/98% or one-to-two-round convergence from synthetic
tests or from a structurally rendered candidate alone.

## Lock the runtime first

For storyboard production, audit or repair, read `references/first_draft_quality_v2.md` and apply the authoritative `runtime.first_draft_quality_v2` contract. Plan complete source events, conditions, causality and conversations before drafting; preserve first candidate observations; report first delivery separately; repair all dependent representations; never claim 98% or two-audit convergence without real batch evidence.

For fresh storyboards and repairs that change blocking, camera, gaze, props or timing, also read `references/production_state_binding.md`. Resolve those decisions together for each actual phase and cut before rendering the canonical fields; collect the complete audit findings before freezing the next repair candidate. This authoring procedure supports the existing gates and does not certify their outcome or change any quality threshold.

For repair-history gates, read `references/current_repair_observation.md`. Keep the source-owned failed history and bind a fresh complete current check; an appended zero or a stale result cannot close the gate. Machine observations do not sign the independent semantic audit.

Before repeating common eye, indoor-light, psychological-audio or transition clauses across a new batch, read `references/authoring_contract_blocks.md` and use its supported explicit fragments. Keep the actual pose, light source, speech and timing decisions separate. For a genuine unsupported case, validate one synthetic ingredient through the real formal and GPT paths before repeating it; retain the first complete candidate before its full preflight. Component tests do not count as fresh-storyboard accuracy or independent audit evidence.

1. When the R10 MCP plugin is available, call `get_agent_status(full_self_test=false)` once at the start of a new chat. Use its fingerprint-bound runtime-test certificate for an ordinary content task only when the service also advertises `output_contract=R10-SPC-1`. A valid older certificate may still support project-state reads, but it does not certify a storyboard commit or workbook export against this contract; reject the old export, use the verified deterministic R10-SPC-1 adapter when the canonical is available, and otherwise record a capability gap instead of delivering the old format.
2. Call `get_agent_status(full_self_test=true)` only after a runtime/rule/schema/script/dependency change, or when the certificate is missing or invalid. Stop on failure; never replace a machine failure with model self-assessment.
3. For every continuing operation, publish a progress heartbeat at least once every 300 seconds containing the completed count or stage, current step, last verified progress, and next timeout point. Before starting a long process, set a no-progress watchdog: 600 seconds for ordinary tool, transfer, deployment, or migration work and 1200 seconds for a known full regression. A repeated waiting message is not progress. When the watchdog expires, stop only the process or session owned by the current task, preserve the last safe checkpoint, and report the exact stop point; never kill the shared service or an unrelated window's job.
4. When the plugin is unavailable and this skill runs standalone, run `python scripts/r10_bootstrap.py --self-test`. If it reports a project root, read that project's `R10_BOOTSTRAP.md`, runtime, schema, conflict crosswalk, and task cards in their declared load order; otherwise use the bundled references.
5. Always require `workflow_revision=R10-PG1`. Stop with `E-BOOTSTRAP-001` when the applicable status/bootstrap check fails.

The active runtime is `V16.3-148-R10-StableRuntime`, rule revision `0.5.70`. `references/rule_registry.json` is the sole editable current rule source; runtime, error, validator, conflict, atomic and task-card views are deterministically generated by `scripts/rule_registry.py`. Run its read-only `--check` at bootstrap and after changes; any missing/duplicate/dangling ID, content, applicability, parameter or revision drift blocks publication. Treat R1–R9 and retired rules as read-only history.

## Keep generation evidence grounded in 0.5.65

Use the registry's single voice clause grammar, including adult/child/explicitly unknown age and bounded crying delivery. Do not invent an adult age or an existing voice baseline to satisfy validation. A source-verified v3 plan may use compiler-owned `performance-evidence-v1`; complete derivation replay must bind the actual actor states, events and plan. Never author this block or infer semantic PASS from `bound`. Preserve unknown expression, gaze and breath; stillness never requires an added gesture or blink. Retain legacy authored chains and their gates when the verified bridge is unavailable.

Read upstream failures before dependent diagnostics. `not_checked` is neither a new content error nor PASS. Early geometry includes every same-scene actor's declared eye, hands and ground landmarks; later initial-world snapshots are only conditional until the earlier actions replay. Point-model visibility is not proof of a complete body mesh. Generated look and cut text must describe actual state change and the verified edit anchor, without copying internal design commentary.

## Finite acceptance under an explicit user limit

Load `references/finite_acceptance_control.md` only when the user has explicitly chosen a still-active limit on this task's test or repair rounds. A general upgrade request does not impose a two-round/one-repair cap, and an earlier closed acceptance record does not control a later user-authorized repair. Preserve closed records; never rename a task to evade an active user limit. Apply any current explicit host contract within its scope, and do not present its budget checks as production-quality improvements. The production constraints below operate on source realization, action plans and shared scene state; they do not ration fixes.

## Enforce the plugin 0.5.24 unified rule and timing contract

This section governs storyboard realization against its registered source. A
user-authorized narrative rewrite establishes a new reviewed source baseline;
it is not silently reclassified as source-preserving dialogue adaptation.

In every R10-SPC-1 shot, keep the 27 top-level fields unchanged and make `音色` the sole complete delivery specification. Dialogue shots must use the exact ordered nested labels `基础声线、言语行为、当前表达、发声方式、音量、语速与节奏、呼吸、停顿、重音、尾音、禁止语气`; `发声方式` is an empty nested group heading, never a top-level field. Baseline voice covers age feel, register, thickness, brightness/depth and stable traits; emphasis quotes exact words from the actual shot dialogue; tail direction is explicit; prohibited tone has two to four items. No-dialogue shots use `无对白，不适用。`. Reject free-form one-line voice, missing/reordered labels and the generic neutral suffix. Independent audit must cite every dialogue shot's `field:shot_id.音色` in canonical order under the audio layer.

Keep dialogue on two explicit tracks. `原文直接对白` remains byte-for-byte and punctuation-exact under THG-05. For authorized adaptation, do not decide from quotation marks or a list of speech verbs. Classify every in-scope narrative unit, in Source Ledger order, as `叙述性会话场景`, `混合会话场景`, or `非会话叙述`. Treat question-answer, persuasion-decision, command-response, report-reception, excuse-verification, and evidence-judgment as conversation even when the prose contains no quoted line. If a character must speak for another character to know, answer, act, justify, verify, or decide, restore explicit dialogue beats and listener reactions; never replace that exchange with silent ledger handling, nods, looks, or prop actions. Lock `source_lock.adapted_dialogue_contract=source-fact-dialogue-v1` and submit a scope-bound `prevention_evidence.dialogue_adaptation_audit`: every in-scope unit binds exact source text, scene semantics, communication functions, exchange participants, speech-necessity basis, speaker basis, fact atoms, adapted text, target shots, authorization, `plot_change=false`, `new_plot_facts=[]`, and `entailment_status=entailed_by_source`. Independent audit must cite every `source-unit:unit_id` in Source Ledger order and every adapted target shot's `field:shot_id.画面内容` in canonical order under the source/dialogue layer.

Apply the current THG-13 registry to actual authored eye events, actor identity and visibility. Stable gaze and zero blinks are legal; face visibility alone does not require added focus shifts, eyelid changes, breathing or substitute motions. Check the named start and end targets only for an actual gaze change. Already-authored blinks must respect emphasis windows, visibility, closed-eye state, counts and asynchronous timing. Static GPT keyframes preserve the actual initial eye state, including supported closed eyes, and never include a blink process. Missing identity or visibility evidence remains unknown, not a request to invent performance.

For every ordered canonical of N shots, derive exactly N−1 adjacent pairs and audit every pair across character position, body orientation, gaze landing point, held props, doors/windows, action progress, and light direction. Persist the ordered pair IDs, both state hashes, boundary type, result, explanation, count, 100% coverage, and ordered-list SHA-256. Independent audit uses `semantic-audit-v9-server-owned-obligation-coverage`: its spatial layer must submit the same complete `pair:left->right` sequence, N−1 count, and hash. Missing, duplicate, reversed, non-adjacent, reordered, unexplained scene/episode boundaries, or hash drift fails THG-14 and blocks a certificate. Read the current server-owned audit obligations through the workflow-integrity entry above; this paragraph is not the complete checklist.

For every GPT keyframe or other text-to-image projection, first classify candidate content as directly static-visible/camera-controllable, requiring translation into visible evidence, or forbidden from a still frame. Keep wardrobe, hair, props, spatial position, one static performance instant, camera/lens/depth, sourced lighting, color/material relationships and relevant negative restrictions. Translate abstract mood, symbolism and audible activity into visible face/body/spatial/material evidence; remove dialogue/audio, timing, movement, transitions, blink processes, future narration and unresolved alternatives. Choose lighting only in the order time → space/doors/windows → weather → actual main/fill sources → direction/height → lit subject → exposure/material → narrative function → same-scene continuity. For an ordinary interior, default to clear air, readable non-white background, front/side diffuse modeling and paper-diffused daylight through closed windows; do not author haze, smoke, visible crossing beams, full-frame soft-focus/diffusion, strong backlight without an open aperture, or a door/window state change. Local smoke or mist requires a source already established outside the lighting fields, localized scope, no spread/occlusion and readable background together. An incense burner cannot be invented by its own smoke prompt; a candle does not automatically produce haze. Reject generic smoke and English halation as well as Chinese equivalents in ordinary interiors. Real practical-light edges alone may carry extremely faint local halation. Convert dreamy indoor mood into color, optical depth and visible performance without requiring diffusion. An open aperture must be established before lighting can use it; retain clear air unless a separate atmospheric source is justified. Outdoor backlight requires a real source; haze and visible volumetric rays additionally require an actual scattering medium and matching weather/time. Rim light, eye reflections and halation likewise require their physical preconditions. THG-17 and independent audit must cover all four lighting fields for every shot in canonical order.

## Recommend a repair reasoning mode after every audit since 0.5.26

Every initial audit, re-audit, post-repair verification and cached audit report must end with **本批修正模式建议**. Read the sole policy at `references/rule_registry.json` → `runtime.audit_repair_mode_advice`. In plugin mode, present `data.repair_mode_recommendation` alongside the audit findings; for local or historical reports without it, apply the same policy and add a report annex. Include the recommended effort, concrete reasons tied to this batch, affected shot IDs or original report locations, alternatives and conditions for increasing effort. For mixed batches, distinguish independent simple edits from coupled work; issue count alone never determines effort. No outstanding content issue after a passing audit means **无需修正**. A blocked/incomplete audit means **待补充建议**, not a clean bill.

Use the current model and actually available interface efforts when known; otherwise disclose that availability is unverified. The configurable defaults are Low for explicit mechanical edits, Medium for local semantic repairs, Extra High for cross-shot/structural dependencies, and Max for unresolved rule conflicts or repeated repair root causes. These are heuristics, not measured accuracy guarantees or mandatory minimums. The user may choose another available mode. Never claim to switch the user's model or thinking mode. Keep all quality gates unchanged. Missing advice requires only a report supplement: never convert PASS to FAIL, reopen an audit, create a content error, require another window, assign a window role, or request repeated authorization just for this advice. Continue already-authorized repairs in the same window; do not rewrite signed historical reports/certificates to add the annex.

## Recover an unbound workbook in plugin 0.5.25

When an imported workbook has a formal master but no bound canonical, read `references/workbook_canonical_migration.md`. Use only its explicitly authorized exact-source migration route; ordinary audit and source import remain read-only with respect to binding. The existing full preflight and independent-audit gates still apply.

## Keep project content in ChatGPT Library in plugin 0.5.16

When `get_agent_status(project_id)` returns `mount_required`, treat its signed `content_storage` pointer as the only locator for that project. Materialize the exact `bundle_library_file_id` from ChatGPT Library and pass it to `migrate_project_state(storage_action="mount_snapshot", snapshot=...)`; the service must verify both the immutable bundle SHA-256 and the full project-directory tree SHA-256 before exposing the project to any production, audit, repair, status, or read route. Never substitute a same-named file, another Library version, a local reconstruction, or remembered chat content.

The Library storage lifecycle is two-phase and fail-closed. For an existing persistent project, save the complete immutable server snapshot to Library, materialize it back, verify its SHA-256, then call `migrate_project_state(storage_action="register_snapshot")`; registration stores only a signed Library file ID/path, bundle hash, tree hash, file count, expanded size, status, and monotonic generation, and deletes nothing. After any mounted project mutation, call `storage_action="export_snapshot"`, save the returned bytes as a new Library file/version, materialize that exact Library result back and compare the returned bundle and tree hashes, then call `storage_action="commit_snapshot"` with the prior generation. Only a committed pointer may authorize `storage_action="unmount_snapshot"`, and unmount must refuse when the mounted tree contains unsynchronized changes.

In `SHORTDRAMA_PROJECT_STORAGE_MODE=library`, original DOCX/PDF/text, adaptation plans, storyboard XLSX, canonical JSON, extracted content, audit reports/evidence, full handoff/recovery records, Hub, ledger, certificates, traces, and migration journals may exist only in ChatGPT Library or the operating-system temporary runtime. The server persistent volume may retain runtime rules, restart-stable integrity/download secrets, and the minimal signed Library pointer registry. Preserve every historical byte inside the Library snapshot, including all 11 legacy handoff chains; do not compact, rewrite, relabel, or delete those records during migration. Deleting the old persistent project directories is a separate destructive step allowed only after every project pointer is registered, Library readback hashes pass, library mode is deployed, the selected project mounts with an identical tree hash, and the user confirms the exact deletion targets at action time.

## Enforce the 0.5.5 generation-first quality gate

For every new full storyboard or complete scene/episode rebuild in plugin mode, execute this exact order without skipping or reordering:

1. Call `get_agent_status(project_id)`. If it reports `migration_required`, stop ordinary production and use an authorized rule-improvement/version-management work order to call `migrate_project_state(action="plan")`, inspect the before/after hashes and compatibility report, then call `migrate_project_state(action="execute")`. Historical artifacts, ledger events, issue histories, and occurrence locations remain byte-for-byte read-only. A legacy-event migration must seal them in a replay checkpoint bound to the explicit signed-journal migration ID, old-ledger canonical hash, prefix hashes, scope aliases, and round boundaries; every later load/mutation must verify that checkpoint against the signed migration journal and CAS. The checkpoint's requirement marker is not itself authorization. Do not continue until status is valid and executable.
2. Call `query_project_issues` before generation and bind the returned active prevention profile to the production task. Recurrence identity is pattern-based across batches and versions; an episode, filename, shot ID, or mutable evidence string is an occurrence location, not part of the defect identity.
3. Generate one canonical semantic truth and call `preflight_storyboard_draft(scope_kind="scene")` after every complete scene. A failed scene preflight must be repaired and rerun before generating or accepting downstream scenes. The service records the failed draft event and updates recurrence/prevention evidence, but creates no artifact, version, XLSX, export projection, successor pointer, or handoff.
4. After every scene is clean, call `preflight_storyboard_draft(scope_kind="full")` on the exact final canonical. Preserve its signed `draft_preflight_id`; a different canonical, rule, validator, session, work order, prevention-profile hash, or project invalidates it.
5. Call `commit_storyboard(..., draft_preflight_id=...)` only with that exact full-scope, commit-ready certificate. Never reconstruct, guess, or reuse a certificate from another draft.
6. Send the immutable production handoff to the separate `independent_audit` authority and require the exact clean independent certificate before archive/sign-off.

The immutable storyboard first-draft quality target is: overall correctness at least `98%`, direct usability at least `98%`, every episode's correctness and direct usability each at least `98%`, and new local issue rate at most `2%`; hard errors, major issues, known-issue recurrence, and systemic duplicate patterns must each equal `0`. Compare unrounded counts with the thresholds. These thresholds grade an actually evidenced first draft; an empty issue list without complete checking is not first-generation evidence. They do not waive a validator. A full preflight is commit-ready only when no issue remains. Final independent storyboard audit remains `100%` across all eight layers with blocking, residual, and introduced issues all `0`. For narrative artifacts, use the separately frozen scene/requirement denominator in `references/narrative-production-constraints.md`; do not reinterpret software-test counts as content quality.

Keep responsibilities separate: production authors and repairs the canonical before commit; deterministic code projects outputs, enforces gates, binds hashes/certificates, and records every failed draft; independent audit reads the committed immutable artifact and searches for omissions without generating or repairing content. Audit is a second defense against missed semantic defects, not the primary cleaner for known template, schema, continuity, timing, or projection errors.

## Bind dialogue only to the imported source

For source-preserving storyboard production from a novel/script and its storyboard audit, treat only the server-registered source file whose payload SHA, Hub authority entry and artifact-metadata source role cross-bind as authority for audible dialogue occurrences and speakers. Use `source-dialogue-authority-v6` with the closed grammar `source-dialogue-closed-grammar-v6.3`. The authority manifest SHA in the preflight report and signed draft-preflight record directly binds the source fingerprint, role, complete occurrences and grammar SHA; the grammar SHA transitively binds the implementation-source SHA, while artifact metadata references the signed record through `draft_preflight_id`. Candidate storyboard inventory, `source_lock`, issue ledger, cognition/anchor data and candidate speaker names are claims to check, never inputs that may teach the parser what the source says. For user-authorized story restructuring, first establish and review the new narrative baseline through `references/narrative-production-constraints.md`; never pretend the change was already asserted by the old source.

Extract every audible occurrence with exact text and punctuation, including role-colon/newline script forms, multiple speakers on one line, quoted/unquoted speech and cross-sentence read-aloud cues. Its source offset begins at the first audible content character after authorized wrapper/delivery stripping. After consuming a cue, parse every remaining role/visual marker run in source-offset order. Exclude screen/UI/subtitle/note/sound/letter text unless the source proves it is audibly read. Strip only grammar-authorized speech actions/adverbs from a speaker; never guess an unknown residue, a marker fused without a legal boundary, or a name token containing stage/visual structural terms. If the closed grammar cannot uniquely classify an occurrence, speaker, separator, quote boundary or read-aloud object, fail the complete preflight. That failure may write diagnostic/learning evidence only and must create no artifact, version, XLSX, projection, successor or handoff.

## Load legacy compatibility only when requested

Only when status or an explicit authorized task identifies legacy window-bound records, evidence backfill or stale handoff recovery, read `references/legacy_authority_compatibility.md` in full and the exact release references it routes to. That reference preserves historical identities, immutable evidence, exclusive leases, CAS and separate recovery work orders. It does not apply role restrictions to current user windows, and a rule deployment is not historical handoff recovery.

## Keep window orchestration within the authenticated account role

Use the current server-advertised tool set and account role: Admin has 24 tools and Producer has 21 in 0.5.35. Producer may produce, modify, audit, repair and export, but may not alter rules, templates, validators, runtime, configuration or member permissions. For public MCP calls, `begin_project_task(action="create")` creates a window-neutral work order. Within the same authorized account role and namespace, a trusted ChatGPT window may create or continue eligible production, independent-audit and repair work orders; never ask the user to find an old window to restore access. The trusted transport session is request provenance, not an account-role grant. Window-neutral status and `window_role_restrictions=false` describe window orchestration only; they do not disable the Admin/Producer account policy. Do not disclose session fingerprints or internal tokens.

Preserve evidence separation by server identity. Every work order receives its own server-minted authority root, window binding, actor binding, operation, mode, and authorization. Production and audit must differ in work order, authority root, window binding, and actor binding, but they may be requested from the same ChatGPT session. Audit remains read-only and independently recomputes all eight layers; a production preflight is never an independent verdict. Repair still requires an exact signed package plus explicit user authorization, uses a separate repair authority, and returns to the original audit authority root and cycle. Any authenticated window in the same namespace may invoke that exact audit root; another audit root may not replace it.

Window-neutral access does not remove workflow gates. A pending audit, failed draft, or active quality block restricts the next allowed operation and may pause a new production batch, but the user can perform the required audit or repair from the current window. Cloud calls without a trusted host session, another authenticated namespace, stale/tampered evidence, unsigned repair, or invalid operation/mode/authorization still fail closed. Bind scene/full draft preflights and performance checkpoints to the work order's server authority so another authenticated window can continue them without weakening claim, lease, CAS, certificate, or handoff checks.

## Re-audit through fresh successor evidence

An explicit independent re-audit never reopens or overwrites a consumed production handoff. The server must mint one fresh, single-use successor handoff for the next continuous round, bound to the immutable root/parent lineage, original audit authority root and audit cycle, the root's active signed epoch, complete fingerprints, and distinct route/event traces. A failed result may issue one immutable repair package and `audit_to_repair` route only when every blocking issue resolves to at least one canonical shot; explicit `shot_ids` are authoritative and any location expression must resolve to the same target set. Only the latest completed failed lineage's package may authorize repair; every older package is superseded.

Every modern completed certificate binds the exact durable ledger event with `event_sha256`. Each successor additionally seals its immediate parent's certificate HMAC and event SHA inside the signed lineage, and storage rechecks that bridge under the project lock. A legacy certificate that lacks `event_sha256` is never current replay or sign-off authority: it may only be used as the historical parent of an explicit forced re-audit, after exact report/event validation, and becomes acceptable history only after the new successor seals that bridge and completes with a modern certificate.

The lifecycle Schema must fail closed on any partial successor marker: root/parent IDs, sequence, route/event/production trace fields, parent certificate/event bridge, original audit authority/session, server-minted flag and lineage SHA are one required structural authority set. Runtime and storage additionally require the route and event trace identities to be distinct and globally fresh. A successor preserves its root route and source role (`production_to_audit/production`, `repair_to_audit/repair`, or `audit_intake/external_input`) while remaining addressed to `independent_audit`; it must never coerce a repair or external-intake lineage into production authority. Its `prepared`, `consuming` and `consumed` claim shapes must match the signed storage state exactly; a consumed successor's current/latest certificate pointers and top-level/nested consumption-claim snapshots must agree under both runtime and storage validation. Runtime full-regression certificates are independent signed certificate records, never embedded Hub projections. Certificates for one runtime key use a project-lock monotonic signed `certificate_sequence`; same-second PASS/FAIL order never depends on filenames, and an ambiguous legacy same-second head fails closed. A legacy Hub duplicate must require control-state migration; migration removes only that retired projection and preserves the signed certificate records unchanged. Every nonterminal project migration journal (`prepared`, `replaying`, or `rolling_back`) globally fences ordinary writes; only the same migration ID may continue or roll back under a scoped permit. Execute caller CAS must equal the signed `from_version`, rollback caller CAS the signed `target_version`, and an explicit ID never falls back to another journal. A signed WAL and a current PASS runtime certificate rechecked inside the project lock are required before any after-image write; rolled-back re-execute first persists signed `replaying` intent. Prepared/replaying work may be cancelled by exact CAS into terminal `rolled_back`, while exact re-execute of `rolled_back` additionally requires the same unique key, certificate/rules/validator, before CAS, after images and changed paths. Otherwise preserve terminal history and use a new authorized migration work order. Every rejection is byte-level non-mutating.

A failure cannot become PASS by re-auditing the same bytes. The legal closure is failed audit → latest signed repair package → new repaired artifact and handoff with fresh file/source_version/artifact/canonical/trace bindings → return to the original audit authority. Repair accepts only `production_to_audit`, `repair_to_audit`, or `audit_intake` as its exact source route. External intake has no producer telemetry: its root trace is the independent-audit trace that created the intake, and audit completion supplies the verified canonical CAS used by full or patch repair. Crash recovery may resume only the exact server-minted route with the same normalized semantic submission. Normalization lowercases only a valid 64-hex caller `semantic_audit.canonical_sha256`; every other semantic, evidence and identity field remains exact, so a case-only replay of that SHA returns the same signed receipt without minting a successor or adding an event, certificate or round. If the ledger event is durable but its certificate is missing, derive and sign only that deterministic certificate after every event, handoff, trace, cache, fingerprint, result, issue and summary binding matches. An existing certificate must also match the complete deterministic certificate content and authority bindings; a mismatched certificate remains invalid even if it was re-signed with a valid service HMAC, and the rejection changes no authority or projection. A different semantic submission or certificate-only state likewise fails closed with zero mutation. Replaying an already completed signed receipt is a read-only no-op and never burns another round. An `issued` repair package is recoverable only while no downstream repair evidence exists; `consuming` is never accepted as a completed replay; `consumed` is valid only with the exact repair work order, committed successor/base CAS, package-bound metadata, signed `repair_to_audit` handoff and Hub projection. A consumed package may be compensated back to `issued` only under its exact original repair claim token and claim generation, with the fixed base/successor transaction already `aborted`, both the signed handoff and Hub projection `rejected + aborted`, and no handoff claim, consumption snapshot, audit certificate or other independent-audit downstream reference. A prepared or committed base transaction, different claim, live/published handoff, or any audit downstream forbids compensation. Missing package or Hub state is otherwise recoverable only inside the same storage lock after revalidating zero downstream evidence, latest lineage, exact certificate HMAC and fenced single-finisher claim; a consumed package cannot be deleted and resurrected, and stale replay cannot repair projections or return obsolete authority.

## Run the full-project Agent

1. Read `references/full_agent_runtime.md` and `references/project_agent_capabilities.json` for project intake, planning, script/story changes, cross-artifact propagation, system improvement, standalone operation, or lifecycle diagnosis. For an ordinary plugin-backed storyboard create/change/audit/repair or a controlled handoff recovery with a valid runtime certificate, load `references/plugin_execution.md` and `references/incremental_storyboard_execution.md` instead; the service enforces the work-order lifecycle.
2. In plugin mode, use its authenticated `project_id` hub and issue ledger as the operational source of truth; do not fetch or rewrite the two global Library ledgers during an ordinary content task. Resolve and update `分镜项目Agent_项目中枢.json` and `分镜项目Agent_问题台账.json` only for standalone operation or explicit shared-ledger work. A rule update alone does not authorize rewriting project facts. Global archival summaries reference `(project_id, event_id)` instead of copying events into a second operational ledger.
3. Classify the request as `plan_only`, `execute`, `audit_only`, or `audit_and_repair`. Never edit an artifact when the user asks only for a plan, analysis, or recommendation.
4. Create one role-specific project work order, then lock the current authoritative source, latest artifact, target boundary, must-keep, must-remove, and protected scope before acting. Keep an `audit_and_repair` request in one workflow chain, but use a read-only audit work order first and a distinct repair work order only after audit failure and explicit authorization.
5. Treat explicit “生成、改写、修改、新增、删除、替换、合并、拆分、移动、修正后输出” language as execution authorization only for the named scope. Preserve a prior recoverable version and never silently overwrite unrelated content.
6. For any script or story change, create an impact matrix and propagate the approved change through episode beats, source mapping, cognition, scene state, the compact formal storyboard master, anchors, keyframes, audio, timing, numbering, and statistics as applicable. Do not create a second Seedance/batch narrative for facts already authored in the formal master.
7. Load `references/incremental_storyboard_execution.md` for every storyboard generation, regeneration, change, audit, or repair. For an existing canonical, regenerate only the affected stable-UID range plus exact boundaries when upstream structure remains valid; rebuild the whole affected scene or episode when cognition, episode boundary, scene topology, or core shot plan changes. A first full draft still uses the full route.
8. Complete required validation and impact regression, persist the exact project's ledger and full snapshot through its active storage route, and wait for human sign-off before archive. A global summary references project events and must not duplicate their counts; write a shared global file only for a standalone or explicitly requested shared-ledger route.
9. If a requested function or dependency is unavailable, open a `capability_gap` `plan_only/plan_only` work order and record the gap from that same bound window/session with a safe fallback, implementation proposal, risks, and tests. Never pretend an unavailable function succeeded or write a project gap without work-order authority.

## Keep production and independent audit separated

1. Any trusted window in the same authenticated user namespace may create or continue production, independent audit, repair and export, including the entire chain in one window. Keep separate server `production` and `independent_audit` authority roots/work orders; activate a distinct `repair` authority only after audit failure and in-scope repair authorization. Never ask for a new user window or repeat authorization already granted within its unchanged scope. Production may issue only `production_preflight`; only the original read-only audit authority may issue the final pass/fail conclusion. A producer or repair claim is never an audit result.
2. Create one canonical representation for each artifact version and treat it as the only structured truth for generation, export, repair, and audit. Bind it to the source, episode boundary, raw artifact, normalized workbook semantics, parser, schema, runtime, rule, validator, and project-anchor fingerprints. The canonical must reproduce normalized cells/formulas/order, not ZIP metadata or raw XLSX bytes. Reject competing or stale canonical copies.
3. At every production-to-audit, audit-to-repair, or repair-to-audit boundary, create a signed versioned handoff manifest. Atomically claim it once, verify its type, workflow chain, original audit authority, exact fingerprints, authorized scope, objective evidence, cache manifest, and stage-timing trace, then mark it consumed. A repair result must return to the original audit authority root and audit cycle; after a controlled continuation, only that root's active epoch may act.
4. Reuse objective facts only after fingerprint verification: source bytes or normalized text, chunk/read proof, workbook cells and formulas, deterministic canonical parsing, approved project anchors, and an unchanged-runtime test certificate. Treat chapter maps, source mappings, protected-dialogue lists, cognition matrices, scene states, coverage figures, and production preflight findings as claims to test independently.
5. The independent audit must recompute source and dialogue coverage, causality, character cognition, seven-field continuity, visibility, performance, rhythm, compact-master blank-context executability, public-scene people/audio ecology, prohibitions, statistics, residuals, introduced issues, and the final verdict. On every uncached fingerprint set, submit `semantic_audit` for the exact canonical: reviewed shot counts, exactly eight unique layers, a status/summary and concrete evidence IDs for each layer, issue targets/evidence/actions, and a consistent conclusion. A PASS must review at least one shot, contain no issues or blockers, have a PASS semantic conclusion, and use a fresh handoff/stage trace plus the complete fingerprint bindings; a prior failed binding cannot become PASS by changing case, cycle, or filename. Audit reads the committed canonical and deterministic projections; it must not regenerate Seedance text, batches, shots, or export fields. Never synthesize a clean semantic matrix from machine validation or copy the production preflight conclusion into the audit ledger; omission is allowed only for a valid independent-audit cache hit.
6. For ordinary content generation, audit, repair, or archive tasks, verify an existing full-test certificate whose runtime, rules, schema, validator, scripts, dependencies, and environment fingerprints all match; do not invoke `ALL_RUNTIME_MODULES` or rerun the full functional suites. Rerun every required suite after any rule, validator, schema, script, dependency, or runtime change, or when the certificate is absent or mismatched.
7. Cache only content-addressed evidence. Invalidate affected cache entries when source, boundary, artifact, canonical parser, schema, runtime, rules, validator, project anchors, cognition, scene topology, core shot plan, or target-model contract changes. A cache mismatch is a miss, never a warning-only fallback.
8. Record server-observable stage durations and the counts/bytes actually measured for bootstrap/status, source read, canonicalization, delta scope/merge, validation, export projection, repair, export, and ledger/handoff. `materialization` is a legacy trace stage only and must not represent new background generation. New routes report `legacy_generation_calls=0`, `seedance_batches_generated=0`, and `model_authored_derived_chars=0`. Never invent call counts, source characters, payload sizes, retries, or model-stage timing: list ChatGPT planning/generation and every other unobservable stage in `unmeasured_stages`. Mark plugin traces `measurement_scope=server_only`; do not claim an end-to-end efficiency gain without a separate comparable caller replay.
9. If an older or external artifact has no handoff, let the server audit authority create a read-only `audit_intake` manifest and canonical before auditing. The user may request it from any authenticated window. Absence alone is not failure; an existing handoff whose fingerprints disagree is blocking.
10. Use `commit_storyboard_patch` only for an `independent_audit` certificate's confirmed non-structural shot-field issues. Require the exact base canonical and raw-artifact fingerprints, stable shot IDs, certificate issue codes, authorized impact scope, and an unchanged work-order protected scope. Reject episode/scene boundaries, character cognition, source evidence, shot identity/order/timing, scene topology, or core-plan changes with `full_rebuild_required`. A successful patch creates a new JSON/XLSX version, runs the complete R10 validator, and returns to the original independent audit authority before sign-off.
11. Use production-authorized `commit_storyboard_delta` for user-directed changes to an existing storyboard range only when shot count, shot UID/display identity, episode, scene, source mapping, cognition, topology, protected-dialogue evidence, and protected scope remain valid. Version 0.5.5 delta must preserve the exact dialogue text, punctuation, order/segmentation, and speaker identity from the base; reject every dialogue or speaker addition, deletion, rewrite, reorder, split/merge, or reassignment and use the full `commit_storyboard` route for the complete affected scene or episode. Stable-UID, same-count visual action, expression, camera/movement, listener-reaction, or other non-cognitive execution changes may use delta only with refreshed shot-bound evidence and exact left/right guards. Send only changed complete 27-field atomic shot records, stable UIDs, target scope and boundaries; never send `batches` or caller-authored derived text. Version 0.5.5 also does not delta insert/delete/move/split/merge/renumber; rebuild the complete affected scene or episode for those changes or for any upstream evidence invalidation. The server must compare-and-set the parent hashes, reject protected or cross-boundary edits, preserve untouched semantic hashes, recompute timing/statistics, and deterministically project `正式分镜母版` plus `GPT关键帧生成指令` only for export under `R10-SPC-1`. The canonical must not persist either projection, a Seedance column, a batch object, or background-generated Seedance text. Delta reduces authored/transferred duplication; it never reduces the 50 validators, G0–G13, seventeen THG pre-export gates, or eight audit layers and cannot be called by audit or repair authority.
12. Treat the optimized production-to-audit path as complete only when the exact artifact/canonical can resolve its signed full draft-preflight certificate, a persisted production trace, and a persisted independent-audit trace. Return these IDs, the handoff/certificate IDs, cache status and miss reason as `fast_path_evidence`. A missing or mismatched trace/certificate is `fast_path_incomplete`, not a successful 0.5.5 run.
13. When the user explicitly asks why a native ChatGPT storyboard run is slow, load `references/no_api_performance_diagnostics.md`. If plugin version 0.5.3 or newer exposes `mark_performance_stage`, wrap one authorized real run with its five ordered server-received checkpoints and finish with the tool-bracketed attribution report. Do not enable these extra calls for ordinary production, do not accept caller-authored timestamps or hidden-reasoning claims, and do not remove or deduplicate per-shot spatial, environmental, lighting, sound, performance, dialogue, or generation-limit content to make the diagnostic faster. Plugin traces remain `server_only`; diagnostic traces are `tool_bracketed_chat`, not exact end-to-end telemetry.

## Start the safe project Agent

1. Read `references/agent_runtime.md` and use Agent policy `R10-AGENT-SAFE-1` when the user requests a project Agent, cross-window collection, recurring-problem statistics, or rule improvement.
2. In plugin mode, use the exact authenticated `project_id` ledger as the sole operational authority and preserve its complete snapshot. Only for standalone or explicit shared-ledger work resolve the exact shared title `分镜项目Agent_问题台账.json`, create only if absent, replay-validate and replace the same identity. Global aggregation references project event IDs and never double-counts or independently rewrites those events. Bind sign-off/reopen actions to exact basis event IDs rather than timestamps; any rejection must leave serialized ledger bytes unchanged. A legacy pass/sign-off remains non-authoritative until a new complete independent audit clears its quality block.
3. Treat exact ledger events as the only source for exact occurrence counts. Import older chat summaries only as unquantified historical patterns; never invent shot-level counts or claim that inaccessible windows were collected.
4. Record one structured event for every audit, repair, and regression with `scripts/storyboard_agent.py`. Keep the full evidence in the ledger and the user-facing report brief.
5. Keep `can_advance=false` after `fail_current`. Repair the demonstrated root cause and all affected dependencies; do not impose a two/three-round content-repair cap. If an explicitly active user limit or a legacy service lifecycle prevents continuation, preserve its history and report that exact boundary rather than resetting the first draft or inventing a clean result. Formal archival sign-off remains separate from a clean content check.
6. On recurrence, investigate the original decision, its dependencies and why the checker missed it. Record a rule candidate when a repeatable rule gap is demonstrated. Choose local repair or upstream redesign from that evidence; the number of rounds alone does not require a rebuild or a new work order.
7. Never let the ledger mutate formal rules. Require a deterministic validator change, positive/negative/regression tests, conflict validation, all test suites passing, and explicit human approval before a separate intentional skill update can promote a candidate.
8. If the ledger or snapshot required by the selected route cannot be read or written, preserve a local pending event and report the exact unsynchronized route; an unused global ledger is not a blocker for an ordinary plugin task.

## Execute the gated workflow

1. Lock one authoritative input, task scope, protected scope, and `R10-PG1`. Build must-include and must-exclude lists before editing.
2. For any novel, chapter, or continuous prose input that will become a storyboard, first load `references/novel_to_storyboard_intake.md`. Finish the complete authorized chapter read before planning: chunked reading is allowed only for extraction, and generation must wait until every chunk is synthesized into one chapter map. Build boundary context, event/causal map, character start-change-end states, cognition limits, multi-axis source treatment ledger, protected-dialogue list, scope-bound dialogue-adaptation plan, adaptation budget, and beat plan. Require 100% coverage in the chapter preflight; stop on unresolved ambiguity or incomplete reading.
3. Lock the source range and episode boundary. Build Source Lock, Beat list, Source Ledger, Borrow/Delete/Merge/Compress ledger, dialogue-affordance decisions, and a character cognition matrix. Map every formal shot and every direct or adapted key line to source evidence. Never treat C-grade prose as automatically deletable; deletion requires explicit authorization or redundancy evidence, and any time/space/mood/foreshadowing function must be retained elsewhere.
4. Build the seven-field scene-state ledger: character position, body direction, gaze target, held prop, door/window state, action progress, and light direction. Then build `adjacent_continuity_audit` for exactly every canonical neighbor: N shots produce N-1 ordered pairs, including same-scene, scene-cut, and episode-cut boundaries. Each pair binds left `end_state`, right `start_state`, all seven fields, boundary type/explanation, both state SHA-256 values, and the SHA-256 of the complete ordered pair list. Missing, duplicate, reversed, non-adjacent, stale-hash, or under-100% coverage is a hard failure.
5. Plan one core narrative/emotional stage and one viewpoint per shot. Allow a causal continuous action chain inside that stage; split only when a second independent turn, viewpoint, location, or time jump appears. Require a story/information/emotion function for every detail close-up.
6. Select a matching task package from `references/task_package_cards.json` or the project's authoritative copy.
7. Set camera and visibility before performance. Select the actual stimulus, reaction, gaze, expression and physical action from source meaning and the current state; do not charge every shot a fixed chain of extra motions. Stable gaze, stillness and zero blinks are valid. Check authored eye events against their timing and visible anatomy; preserve supported closed eyes in both the initial state and static GPT projection. The current registry is authoritative over historical component-chain examples.
8. Before every ancient-costume live-action keyframe, scene-frame, or i2v prompt, load `references/songyun_humanist_cinematography.md` as the mandatory visual master and lock visual texture separately from story content. For every text-to-image/keyframe request or lighting-choice task, also load `references/text_to_image_visual_prompt_decision.md`, classify every candidate into directly usable / translate to observable evidence / still-frame forbidden, and select light from scene facts rather than mood words. Apply real-camera texture, sourced-light decision, restrained color, lens/depth selection, humanist composition, prompt order, and negative restrictions to every ancient-costume prompt. For night, post-sunset, pre-dawn, candlelit, moonlit, firelit, rainy-night, snowy-night, or otherwise low-light scenes, additionally load `references/ancient_night_cinematography.md`. Adapt the exact palette and exposure to the scene's era, time, weather, location, mood, and real light sources. Reject letterboxing, direct camera gaze, fixed warm daylight, fixed red-candle lighting, fixed lens parameters, unobservable future/symbolic narration, and physically unsupported rim light, eye reflection, halation or volumetric beams.
9. For every street, market, commercial street, alley, gate, dock, station, public restaurant/teahouse, temple-fair, shop public area, or other public-flow scene, load `references/public_scene_ecology.md`. Require location-appropriate ordinary people with explicit density, roles, staggered actions, spatial layers and same-scene continuity. Also require source-matched near/mid/far ambience and dialogue ducking inside the same formal-master record. An empty public scene passes only with both a visible empty-state description and a plot-grounded reason.
10. Generate each shot once in this exact 27-field order: `镜头编号｜时长｜累计时长｜功能类型｜场景连续性ID｜镜头类型｜可见主体｜空间站位描述｜起始状态｜机位｜运镜方式｜画面内容｜音色｜心理音轨｜环境音效｜环境动态｜光影｜光源来源｜光源方向｜色温倾向｜生成限制｜转场类型｜切镜/转场提示词｜参考图锚定｜覆盖原文｜原文依据类型｜原文支撑句`. Load `references/strict_prompt_contract.md` for every new storyboard write, rewrite, repair or eleven-column export. New display IDs use `EP##-###`, cumulative time resets per episode, and `source_lock` records `output_contract=R10-SPC-1`, `target_model=Seedance 2.5`, and `aspect_ratio=9:16`. Every output shot's `生成限制` must contain the exact self-contained phrase `9:16竖屏` and use `禁止额外配乐` instead of the literal token `BGM`. Registered unambiguous negative music synonyms may enter the bounded normalizer; explicit music instructions, exceptions or contradictions still require resolution. Read static descriptions with their actual subject and negation: a prohibition on blinking is not an instruction to blink, but a separate positive action remains an action. `画面内容` is the only place for visible actions, expressions, exact dialogue, dialogue timing, lip-sync, visible breath/pause, emphasis-period performance, listener reaction, end state, and the natural action order; numeric production clocks are internal picture_timing annotations only. `音色` is the only complete delivery specification and must use the fixed nested template `基础声线→言语行为→当前表达→发声方式（音量、语速与节奏、呼吸、停顿、重音、尾音）→禁止语气`; render `音色：` followed by a blank line and the complete block. `发声方式` is legal only as that empty nested group heading; never write it as a top-level shot field. Never write the removed standalone fields `人物调度、动作与表演、台词、发声方式、标点语气、心理音轨属性、生成批次`, and never add a top-level `batches` object.
11. Export exactly eleven columns in this order: `分镜序号｜时长｜累计时长｜功能类型/场景连续性ID｜正式分镜母版｜GPT关键帧生成指令｜参考图锚定｜覆盖原文｜原文依据类型｜原文支撑句｜光影`. The formal cell starts with `镜头序号：EP##-###（x.xs；累计x.xs）`, uses the exact paragraph order in `references/strict_prompt_contract.md`, and combines with the same shot's K lighting cell for blank-context execution. Preserve `空间站位描述`, `起始状态`, `音色`, and all four independent lighting fields: `光影、光源来源、光源方向、色温倾向`. `GPT关键帧生成指令` begins with `画幅：9:16竖屏` and is a deterministic export-only static visual projection from a field whitelist; read only the fixed static input fields. Video-only fields never enter the still projection; mixed static input is rejected rather than shortened. Preserve actual currently visible written text. There is no Seedance column, no generated-batch sheet, and no 4–15-second batch-packaging stage. The service must not pre-generate or persist Seedance text in production, audit, repair, cache warm-up, or background jobs.
12. For a Seedance 2.5 target, load both `references/jimeng_timing_policy.md` and `references/strict_prompt_contract.md`. Every displayed `画面内容` uses natural action and exact dialogue without numeric production timecodes. The internal timing binding retains contiguous, non-overlapping intervals that close on the shot duration. The typed compiler may retain stimulus/start, core action/dialogue and end-reaction roles internally; they do not require three visible paragraphs or added silence. Speech uses one utterance identity and character ranges without repeating its original text. Unknown/legacy targets may remain natural-phase read-only inputs, but every new Agent output is migrated to `R10-SPC-1`. GPT/keyframe projection reads only the fixed static fields, preserves actual visible written payloads, and rejects mixed static input instead of silently deleting clauses. Run the chapter coverage audit before the shot-level audit when `source_ingestion.mode=chapter_to_storyboard`. Recompute exactly eight audit layers: source/dialogue → camera/visibility → spatial continuity → performance chain → shot rhythm → compact-master independent execution → prohibitions/public-scene people/audio ecology → statistics. Under `semantic-audit-v9-server-owned-obligation-coverage`, read every current audit-obligation page and submit the exact required observations, dependency bindings, judgements and issue links using the returned schema. The response owns the complete checklist and transport instructions; evidence-page acknowledgements cannot substitute for the completed independent audit.
13. Validate JSON with `python scripts/validate_storyboard.py INPUT.json --mode audit`; use `--mode repair` after corrections. Before commit or export, require all seventeen `THG-01`–`THG-17` template hard gates in `references/strict_prompt_contract.md`: the original twelve gates plus THG-13 eye/gaze/eyelid/blink/static-keyframe naturalness, THG-14 complete N-1 adjacent-pair continuity proof, THG-15 fixed structured voice template with actual-shot emphasis, THG-16 full in-scope narrative-unit classification plus conversation-scene dialogue restoration proof, and THG-17 still-visible text-to-image semantics plus scene-grounded lighting physics. Recompute the actual repair dependency scope: dialogue changes affect voice, lip-sync, listener response and timing; staging changes affect camera, starting states, keyframes and adjacent cuts. Regress the complete current batch across all eight layers. Repeated defects require tracing the source decision, propagation and checker; rebuild the affected upstream plan when that evidence requires it, rather than choosing the repair scope from the round number alone.
14. After any rule or validator change, run `python scripts/run_golden_tests.py`, `python scripts/test_strict_prompt_contract.py`, and `python scripts/test_public_scene_ecology.py`; require every bundled functional test to pass.
15. In Agent mode, also run `python scripts/run_agent_tests.py`; require every safety and lifecycle test to pass.
16. In full-project Agent mode, run `python scripts/run_project_agent_tests.py`; require every work-order, change-propagation, and sign-off test to pass.
17. Archive only after statistics close, residual and introduced issues equal zero, all machine checks pass, the selected project's ledger and complete snapshot are synchronized, and a real human signs off. Global-file synchronization applies only when that route was explicitly selected.

Steps 14–16 are change-triggered regression suites, not per-content-task work. For an unchanged runtime in an ordinary content task, verify the matching full-test certificate and continue with all content gates and eight audit layers; never use a certificate to reuse a content-quality conclusion.

## Close internally and report briefly

The eight-layer, canonical/XLSX and storyboard-authority requirements below apply
to storyboard artifacts. Narrative plans, scripts and dialogue use the narrative
review scope and evidence stages in `references/narrative-production-constraints.md`;
do not require camera/three-phase fields for prose or reuse a storyboard PASS for it.

- When the user requests audit plus repair, keep one workflow chain with separate server authority roots and actor bindings: original independent audit root → immutable repair package → conditional repair authority creates a new version → impact regression → return to the original audit root for final verification. The user may request every step from one window; never let the production authority, repair authority, or another audit root sign the final verdict.
- When the user requests audit only, finish all eight layers before reporting and do not repair. If they later request repair, perform the repair and the complete internal regression before delivery.
- A production response may say `生产预检通过｜待独立审计`; its production audit overlay must be `PENDING_AUDIT` / `未签发结论`, with issue counts and `audit_trace_id` unset rather than prefilled with zero. It must not say `审计通过`. Keep that production XLSX immutable. Only an `independent_audit` event bound to the exact canonical and artifact fingerprints may create a new immutable signed-audit-overlay artifact/successor workbook containing counts, trace/certificate IDs and the clean-audit wording below.
- Keep the full evidence ledger internally, but default the user-facing audit response to concise Chinese: conclusion, issue count, affected shot IDs with one-sentence problems, and next action. Do not expose long rule explanations unless the user asks for a detailed report.
- Use `审计通过｜阻塞错误0｜原问题残留0｜修改新增问题0` for a clean result. For a failed result, use `审计未通过｜共N项` followed by a short numbered list grouped by shot or issue type.
- Never label work complete while blocking, residual, or introduced issues remain. If closure is blocked, state the exact blocker in one short sentence.

## Enforce the single conflict order

For source-preserving storyboard realization, use this priority without reordering.
For narrative restructuring, first resolve the user's authorized changes and
establish the applicable baseline under the narrative contract; this order does
not authorize retaining an obsolete source fact against that approved change:

`安全合规 > 源文忠实 > 分集边界 > 台词容量 > 统计闭合 > 可见性 > 图生视频可执行性 > 节奏留存 > 美学细节`

Always enforce these resolved rules:

- Select each utterance through `timing_policy` and `scripts/timing_model.py`. Ordinary short/unknown speech keeps the provisional 5 units/s fallback. The provisional 6.3 profile requires source-bound supported/inferred adult status and continuous explanatory in-scene dialogue; it is not a global default and does not apply automatically to children, crying, shouting, narration or inner voice. Its 5.8–6.9 sample variation is sensitivity information, not an adjustable rate or guarantee. Distinguish planned event intervals and estimated speech capacity from verified audio duration; without a bound real track, report actual audio as unverified. See `audit_timing_upgrade.md` for evidence and contract boundaries. Use one timeline: real dependencies add, supported overlap shares time. Utterance-average profiles include ordinary pauses exactly once; meaningful extra silence remains an event. Chapter budgeting, splitting, emphasis and validation use the same profile.
- Zero blinks are legal. For already-authored events, 3–5 seconds allows 0–1 and >5–10 allows 0–2; these are upper limits, never a minimum quota. Check visibility, actual eye state, emphasis and asynchronous timing without inventing substitute motions.
- Specify camera movement as type + subject + path/trigger + narrative effect. Allow one main movement per single shot.
- Describe important emotional shots with concrete source-supported visible performance. Do not require a fixed number of detail categories or replace meaningful action with a list of generic motions.
- Design core dialogue with sound strength, speech rhythm, breath, pause, emphasis, and ending tone; connect punctuation to delivery.
- Keep lighting sourced and continuous across a scene. Do not use bottom light for ordinary romance.
- Keep `光影`, `光源来源`, `光源方向`, and `色温倾向` semantically separate. Reject Kelvin/K values in `色温倾向`, alternative sources containing “或”, and vague temperature labels without a scene-specific warm/cool spatial relationship.
- Keep `source_lock.aspect_ratio=9:16`, and also write the exact phrase `9:16竖屏` once in every shot's `生成限制`, formal master and GPT projection so each shot is executable in a blank context. Continue to reject only the verbose retired phrases `9:16竖屏真人古装短剧截图质感` and `9:16竖屏真人古装短剧单帧`.
- Mark psychological audio as no mouth movement, no lip-sync, no subtitles, and excluded from role-dialogue counts; nevertheless count its real speech time, cross-shot coverage and audible overlap with dialogue.
- Fail any new R10-SPC-1 formal master that cannot execute its declared single-shot duration or whose internal timing binding is missing, stale against the displayed picture text, overlaps, leaves gaps, or does not close on the shot duration. Displayed `画面内容` has no numeric production timecodes and need not have three paragraphs. Legacy optional/natural timing is read-only migration input. Do not apply the retired 4–15-second batch-packaging rule.

## Load references selectively

- Read `references/narrative-production-constraints.md` for narrative analysis, story/adaptation/episode planning, script/dialogue creation or revision, and review of those artifacts or proposed fixes. It defines the narrative tool route and the distinction between source facts, authorized changes, review evidence and first-attempt metrics.
- Read `references/four_source_methods.md` for expression, 16 movements, shot-size/light design, punctuation, and voice templates.
- Read `references/songyun_humanist_cinematography.md` before every ancient-costume live-action visual prompt. Treat it as the mandatory visual master for real-camera texture, sourced-light decisions, restrained color, optical depth, lens selection, candid humanist composition, prompt structure, and negative restrictions. Adapt its concrete palette to the scene facts; do not omit the master because the scene is night, interior, dangerous, rainy, or non-Song.
- Read `references/text_to_image_visual_prompt_decision.md` for every GPT keyframe, text-to-image/scene-frame prompt, or lighting-selection question. Use its three-way prompt classification, scene-grounded lighting order, physical-precondition checks, Song wedding-morning conditional preset, and explicit still-frame exclusions.
- Read `references/ancient_night_cinematography.md` for ancient-costume night or low-light prompts. Its scene facts, source responsibilities, visibility and continuity checks apply to both libraries; human skin, film grain and live-action appearance presets apply only to `photorealistic`. For `animation`, use the explicitly selected 2D/3D art direction and character performance instead of inheriting the live-action presets.
- Read `references/jimeng_timing_policy.md` for every 即梦、Dreamina or Seedance target, any request about seconds/time stages in `画面内容`, and every 10-column export. Keep the single-shot formal master authoritative; derive the keyframe projection deterministically and never background-generate a second video prompt.
- Read `references/strict_prompt_contract.md` for every new storyboard generation, rebuild, repair, audit of prompt format, or eleven-column export. It defines EP numbering, episode-local cumulative time, the exact fifth-column label and formal-cell paragraph order, natural action prose with no displayed numeric production clocks, qualitative lighting rules, removed fixed phrases, and GPT projection exclusions.
- Read `references/no_api_performance_diagnostics.md` only when the user asks to measure, compare, or diagnose native ChatGPT storyboard duration without API access. It defines the five checkpoints, honest attribution boundary, thinking-mode A/B contract, privacy limits, and zero-quality-reduction rule.
- Read `references/novel_to_storyboard_intake.md` before converting any novel chapter or continuous prose into a script, beat plan, formal storyboard, or production batch. Require complete-read proof, lossless source treatment, protected dialogue, state/cognition transitions, adaptation budget, beat planning, and pre/post coverage audits.
- Read `references/public_scene_ecology.md` for every public-flow location. Apply its ordinary-person density/role/action/layer requirements, concrete environmental sound layers, audiovisual source matching, dialogue ducking, formal-master completeness, empty-scene exception and continuity gates.
- Read `references/storyboard_runtime_rules.json` for executable policy, catalogs, priorities, and error definitions.
- Read `references/storyboard_schema.json` before creating or converting storyboard JSON.
- Read `references/conflict_crosswalk.json` when old and new rules disagree.
- Read `references/error_catalog.json` for evidence-backed repairs.
- Read `references/task_package_cards.json` to bind task type to required modules and outputs.
- Read `references/validator_ruleset.json` and `references/atomic_rule_registry.jsonl` for handler-level or atomic-rule audits.
- Read `references/template_library.md` when producing formal ledgers, shot tables, audit reports, or archive forms.
- Read `references/golden_tests.json` only when changing or diagnosing the validator.
- Read `references/agent_runtime.md` and `references/agent_ledger_schema.json` when operating or diagnosing the project Agent.
- Read `references/full_agent_runtime.md`, `references/project_agent_capabilities.json`, and `references/project_agent_schema.json` for full-lifecycle routing, script/storyboard changes, project state, production tasks, or missing-capability handling.
- Read `references/incremental_storyboard_execution.md` for the two-permanent-plus-conditional-repair server-authority protocol, window-neutral orchestration, full-versus-delta routing, stable-UID/CAS scope protection, compact-master export projection, duplicate-generation prohibition, and honest performance measurement.
- In the bundled MCP plugin, also read `references/plugin_execution.md` before any tool-backed task so the tool route, persistence proof and window authority match the current server contract.

Keep evidence concrete: include shot ID, field, source sentence, computed duration, or file/version status with every warning or failure.

## Current shot design and output

For a change of time or place, consult `references/scene_narrative_contract.md` and the live `production_prevention_contract.scene_narrative_policy` during shot planning and state-continuity review.

Read `references/shot_design_contract.md` and the live `production_prevention_contract.shot_design_policy` before planning. Freeze each shot's design, real scene anchors, grounded performance and duration exception before rendering. Ordinary shots are at most four seconds; longer shots require the registered per-shot exception. A long line alone is not an exception. Preserve exact dialogue across camera changes. Close-class framing (medium_close/face) is an approximately 60% episode style target, never a forced quota.
The master keeps A–J in place and adds K (`光影`) with all four labelled lighting values. E omits those lighting paragraphs and the literal `可见主体：` label but preserves names; F retains static lighting and identity. Copy E plus K for video execution. Never paste internal design reasoning into E/F. Old ten-column workbooks remain read-only compatibility inputs, not a current export choice.

An explicit user-authorized administrator project setting may select
`master-lighting-v1` through `begin_project_task` (see
`../../docs/project-master-lighting.md`). Only that project includes the same four
lighting paragraphs in E as well as K. Bind the selected variant in the canonical
extension and effective delivery fingerprint; all source, voice, timing and audit
requirements still apply. Do not edit an exported workbook to simulate this option.

0.5.49新生产读取在线v3计划与shot_design v2：4秒目标不触发自动切镜，4—6秒完整短句有独立通道；cut_anchor与备选绑定实际台词/动作，镜数是参考，整批节奏必须独审。沿用同一计时、状态与十一列表格，不输出内部理由。6秒以上对白和未支持运镜/音频能力保持限制。本轮按用户要求未测试，不宣称内容验收或首稿98%。见docs/UPGRADE_0.5.49.md。

0.5.50 已补入有源间接言语的生成前独立审查：具体来源、事实、说话人与措辞冻结后，复用 narrative 工具及签名记录进入编译。原文给定对白继续逐字保护，最新 fail/unknown 或版本变化会阻断旧批准；转译批准不替代完整分镜审计。协议见 references/source_dialogue_review.md，升级说明见 docs/UPGRADE_0.5.50.md。

## Explicit review and executable rule bindings

Do not expand rule-level or episode-level default PASS into shot verdicts. Each current obligation requires its own actual observations and judgement; missing or unsupported review stays unknown. Read every additional observation reference and machine finding, including neighboring cut, starting-state and sound fields. A known machine conflict cannot be cleared by a reviewer PASS. Preserve legitimate stillness, silence, offscreen speech and source-authorized transitions. The serializer scripts/serialize_audit_review.py only accepts explicitly keyed per-obligation decisions and never creates a PASS. Existing quoted evidence is not proof that a judgement is correct. Check whether the current bound text already satisfies an obligation before asking for a missing keyword or template. Confirm a checker defect with both a legal near-match and a real error; preserve every historical judgement and repair the current checker rather than padding correct content.
