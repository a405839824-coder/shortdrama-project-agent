---
name: shortdrama-storyboard
description: 短剧项目的原文导入、剧本改编、分集、分镜生产、局部修订、独立审计与文件交付。整合分镜导演和可选 3D 动漫特效库，处理跨镜动作、声画、人物知情及特效变化。适用于已有项目、正式母版、Seedance 提示词、项目预检与签核。
---

# 短剧分镜项目

## 按交付目标选择工作

先看原文、用户指定的画风和现有首帧，找出这场戏必须发生的变化。把角色已知、观众已知和下一镜才揭示的信息分开。用户只要一段设计或修改意见时，直接给成稿或具体镜号，按需使用以下入口。

- 人物出场、对白反应、机位运镜、首尾承接或视频提示词，按[分镜导演](../storyboard-camera-direction/SKILL.md)选择观察点、动作与剪点。没有新信息时允许保留同框表演。
- 明确使用 3D 动画且需要特效时，按[特效导演](../battle-vfx-director/SKILL.md)从小说提取作用对象、机制和结果。查本场涉及的模块，允许改造或新创。特效改变可见性、受光或动作时，把变化交给分镜导演校准一次。其他画风沿用已选风格。
- 混合场次及局部修订参照[场次交接与剪口复核](references/direction_workflow.md)，沿用同一组镜号和已确认的原句。复核修改引发的后续影响，输出用户要的版本。工具返回的差异需结合原文和画面判断。
- 项目生产、写入、审计、修复和正式交付按下方项目流程执行。涉及真实项目时先检查权限、状态和现行合同，按原有字段提交。

## 正式项目

开始项目操作前读取[项目生产、审计与交付](references/project_workflow.md)，其中的路径相对本技能根目录。运行 R10-PG1，rule revision `0.5.71`。连接服务时调用 `get_agent_status` 核对角色、当前版本、冻结计划和能力。独立源码运行时先用 `python scripts/r10_bootstrap.py --self-test` 验证本地环境。服务端选库、正式预检、确认后的提交、独立审计、签名回执和人工签核各自保留。

新生产须明确选择 Seedance 2.5 画风与素材职责，保护原有因果、逐字对白与交付范围。首稿留存，按场及整批预检，使用同源的正式母版与静态关键帧。正式生产使用固定机位和镜间换位，要求连续运镜时保留创意稿并标明重放限制。缺少依据或执行能力时说明具体影响，完成其他已获授权部分。

Displayed `画面内容` has no numeric production timecodes. The keyframe validator rejects mixed static input instead of silently deleting clauses. Follow the current field contract, including source timing, voice, actual visible content and all eight review layers.
