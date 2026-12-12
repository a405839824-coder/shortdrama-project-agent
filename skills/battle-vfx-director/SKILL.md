---
name: battle-vfx-director
description: 为已选 3D 动漫风格的小说改编、漫剧分镜和视频提示词设计战斗、异象、变身与环境特效。处理招式变化、碰撞、材质形变、跨镜动作和声光延续，也可诊断已有镜头。可独立使用或接入短剧分镜项目。
---

# 3D 动漫特效导演

先判断本场有没有需要设计的效果。只在用户或当前项目明确选择 **3D 动漫**（`animation` / `3d`）时调用随附库。单独查看或检索资料可以直接答。普通文戏只做需要的调度，2D 和仿真人沿用各自的风格。风格未定时先从已有材料核对，仍不明确可先梳理中性的原文因果，在需要选定风格时再确认。

## 根据这一场设计

读当前原文、前镜结果和已确认设定，先说明谁要达成什么，什么力量或媒介起作用，如何改变局面，下一镜必须继承什么。保留原话、因果、知情顺序、限制和胜负。画面留白可主动设计，未给的关键结果保留未知。已有分镜只修请求涉及的动作与必要的相邻剪口。

按[小说适配](library/modules/novel-adaptation.md)确定本场作用方式，再按问题选读[特效索引](library/library.json)。定位 `task_routes` 中的任务或匹配 `modules` 的 `use_when`、`keywords`，从索引所在目录打开相对路径。只取能解答当前问题的部分，允许跨类借用、组合、新创或完全不用已有造型。

- 新机制、规模与变化可查[材料与空间](library/modules/effects-and-formations.md)、[变招与余势](library/modules/technique-variation-and-vfx.md)、[活体元素](library/modules/living-fire.md)。
- 交锋时对齐[触点与结果](library/modules/collision-impact-and-staging.md)、[颜色与烟体](library/modules/collision-color-and-smoke.md)、[表演与形变](library/modules/motion-mechanics-and-readability.md)。有多方行动再看[多人调度](library/modules/ensemble-staging-and-threats.md)。
- 镜头交接查[动作连续](library/modules/action-transition-continuity.md)、[机位与剪口](library/modules/shot-scale-camera-and-cuts.md)和[光影与声音](library/modules/light-sound-terms.md)。交付时用[场次交接](library/modules/library-application-and-state-handoff.md)，诊断时用[复核](library/modules/review.md)。

## 写成可拍的结果

把主体、路径、作用位置、形变、角色应对，以及力量停下后还在变化的部分，写回当前分镜或逐镜提示词。选观众必须看清的事件，已有机位能看清就让表演继续。首帧只写当下可见状态，视频从该状态往后演，区分镜内运镜与切换机位。按原定图序、引用、时长和整组或逐镜方式交付。

已有分镜导演稿时沿用场号、镜号、起落幅和剪点。特效遮掉关键动作或提前揭示身份时，先调整效果空间和出现时机，再评估是否需要换机位。只输出用户所需成品。正式生产依项目当前模板、工具能力和审核结果，独立设计可直接交文本。没有动态素材只能核对设计，有成片时逐项说明实际看到和听到的部分。
