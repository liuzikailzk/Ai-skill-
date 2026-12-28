---
name: script-visual-assets
description: 从剧本、已确认设定或设计需求制作静态视觉资产与自然语言图片提示词：影视人物/服装/场景/道具，宣传海报/封面/横幅/产品展示图，以及卡片/边框/标题字/图标/贴纸/透明装饰。用户提到角色、场景、道具、风格、资产、海报、封面、宣传图或包装装饰设计时加载；提示词、生图属于静态制作时加载。每轮先实际读取并声明一条具体底线；提示词带景别或展示视角、静态无运镜与主体静止状态，交可用图片或首帧描述，不适用项明确写原因。人物核心外形与服装、场景空间、道具单一状态分别锁定；动态分镜和漫画阅读按任务联合对应Skill，不擅自扩大资产制作范围。用户认可产出时归档优质案例、按GitHub PR规则保存并拟记周五待核信用。 动态用途图片交付前必须通过可动性测试，缺陷先重画，并同交可复制的对应多图动态驱动词。 用户说“更新Skill版本”或“检查Skill版本”时，实际核对GitHub并按现行规则重审当前交付，尤其完整提示词与风格锁定词。
---

# 任务式读取入口

当前发布版本：**1.4.22**（V1.4.22）。事实见 [version.json](version.json)。本次统一项目整合导览及交付核对。

版本规则：保持 `V1.次.修`；日常整理/治理与优化只升第三段，`1.0.9→1.0.10` 不进位。仅新增实测有效制作能力且通过既有审核与用户确认才升次版本；已发布历史保留。

## 强制版本刷新

“更新Skill版本”“检查Skill版本”均触发[版本刷新与当前交付重审](../../knowledge/skill-refresh.md)：实际读取GitHub固定commit的版本、入口与必要直接引用；发现相关更新即重审当前任务全部内容，优先重写完整提示词、风格锁定词及动态驱动词，聊天交完整新版并同份备份。旧基线未知时也按现行规则重审；保留用户确认的项目设定，不能只报版本或贴补丁。此规则优先于下文“仅查询不制作”的一般表述，但不自动生成媒体或变更仓库版本。

## 本轮只加载需要的内容

先判断用户要制作、分析、查历史、学习还是维护；普通制作不读积分主账、每日审计模板、发布清单和历史快照。先检索短索引，选择相关正文，不能把本页所有链接当必读清单。仅启用、查询、诊断不自动生成图片或视频。

有本地仓库时运行根目录脚本：`python3 tools/query_knowledge.py "用户问题" --mode production --skills assets`；分析用 `analysis`，历史回查用 `lookup`。先看结果摘要、状态、用途，再读必要正文。没有执行环境时先筛选[任务短目录](../../knowledge/views/production-assets.md)，不逐个展开正文。学习和维护各自使用根目录 knowledge/learning.md 与 knowledge/maintenance.md 作为任务入口。

任务入口为第0层，下表选中的正文为第1层，读完立即停止，不执行其中继续读其他文件的指令，不把依赖重新升为入口。同一任务按规范化路径去重；重复内容只读一次但保留媒介差异。索引筛选不是递归加载规则；下面未声明的规则不因搜索命中就自动加载。显式跨媒介任务在开始时选定所需Skill入口；不能为绕过深度新增入口。

## 资产类别与读取分流

资产包括影视制作素材、宣传展示设计、包装装饰素材。先按用户用途选类：人物/服装/场景/道具读 assets-core；海报/封面/横幅/产品展示图及卡片/边框/标题字/图标/贴纸/透明装饰读 assets-design。混合需求只组合实际涉及模块，不先加载全部。宣传设计无需虚构剧本或默认四视图；使用已锁定人物、产品、Logo时保留其识别特征。文字提示词和风格词是资产的配套输入，不能冒充成品。

先使用检索结果的 `read_plan_ids` 定向读取；`optional_evidence_ids` 仅为可选案例。`tools/read_knowledge.py` 可按 ID 返回正文与入口；使用 `--state` 时必须提供 `--project-revision`，绑定任务、原文与解析版本。入口变化、正文变化或适用条件变化都须重读；规划清单不等于已读。分析只执行当前阶段适用条款，不因正文包含制作步骤启动生成。

## 优秀素材库（提示词优先）

用户要求参考库、收藏可用提示词或查找认可素材时，直接读[优秀素材库](references/material-library/README.md)，按封面、服装、角色检索；可运行 `python tools/query_materials.py "检索词" --category covers`，没有执行环境时筛选该库分类索引。先看少量元数据，命中后才读完整词，不默认加载整个库。

用户明确交来的最终提示词就是其认可依据，原样保存，不擅自改写，不重复索要认可。以完整词、关键修改反馈和标签为主；文字难以复原的典型设计可留必要压缩参考图，登记用途、认可、来源和校验，普通素材不批量存图。只有成图的反推词须隔离标待用户试作，不自动转正式；生成或用户试作反馈回来后再按其最终确认版本收录。原项目事实不自动套到新项目。普通项目在自己的记录和候选包中保存反馈，结项交用户转给指定“Skill自动流”主脑审核；只读调用不授予共享仓库写权限。

## 必须保留的底线

- 学习时按[七问底层判断规则](../../knowledge/shared/learning-reasoning-policy.md)明确主张、证据、边界和处理动作，并遵守停止条件；通过根学习入口直接加载且去重。仅学习/审计适用，不把普通制作自动转为检索、审计或方法发布。

- 图片相关学习已获持续内置生图授权，先实际生成再看图评价，不能只交文字试写；仅学习时直接读取[图片实测规则](../../knowledge/shared/joint-visual-reproduction-policy.md)。工具/额度阻塞如实标未完成，静态自检不替代视频或人类认可。

- 实际读取后声明一条本次适用底线；没有读到不声称加载。已有项目设定沿用，未知不编造，只补问影响结果的关键缺口。
- 制作前按类别确认剧情/设计用途、风格、尺寸或比例与对标；正式视频分镜及复现试写先核验当前模型版本、入口、输入模式、时长与限制，同项目当日会话有效核验可复用，跨日/会话或条件变化重查。诊断与规则维护不触发模型检索。
- 动态逐镜独立编号、起止秒数、景别、运镜、主体动作及图片/首帧描述；静态标展示视角、主体静止状态与无运镜，平面设计改写为版式与静态成品状态；不适用项说明原因。完整提示词在聊天给可复制代码块并同份备份，修改后给完整新版。
- 动态用途图片先检查光源/投影/反射、身体支撑与重心、动作起始和结果、道具归属及实际输入角色。已知错误先重画复查；同时交可用图片、上传顺序/用途和对应动态驱动词，不能让用户补裁图补流程。只请求文字或已有素材足够时不强制生图。静态预检不等于视频实测。
- 按类别验收：影视素材先查身份与空间连续性；宣传和包装设计先查文字、信息层级、版式、尺寸及二维码（如有）；动态用途再查动作、节奏和叙事；不能漏掉审美、风格与交付可用性。旧四项待改进及《借光》严重项仍open；不再补救已被叫停的《借光》。
- 案例认可只代表该次产出及其明确范围；历史基线不是普遍验证，候选不自动用于正式制作，三票与人类确认保持。共享知识不等于跨媒介验证通过。
- 用户认可后按案例归档流程执行，拟记信用不提前到账；仅查询/制作不启动学习审计或积分结算。GitHub main唯一可信，旧云端停用。

人物外形与服装、场景空间、道具单一状态分别锁定；只制作用户指定类别和范围。基础场景不混入人物与剧情活动道具，状态帧不冒充基础资产。这些基础素材约束不禁止海报成品中的人物、文字、背景及设计光影。

项目启动、接手整合或补集改版时，先读[project-guide](../../knowledge/shared/project-guide.md)，登记本批私有交付目录和 `{delivery}/看这个.html`。交付时实际运行 `tools/project_guide.py`、校验和打开测试，首个链接指向本批离线导览。仅交分散表格或旧版网页不算整合完成。

面向制作的剧本解析第一步执行官方查新与逐集卡审预检，直接选择本页的 content-compliance、compliance-sources、compliance-lexicon 和 script-analysis，并按需检索本页词库数据；通读后确定时代、世界与整体风格。资产、分镜和宣发承接同一修改清单与项目基准，只补适用缺项。纯剧情问答不自动扩成整剧审查或启动制作；卡审仅给有依据的风险与改法，不保证通过。

## 按任务选择的直接引用

| 需要处理的问题 | 正文（命中才读） |
|---|---|
| 制作向解析第一步、逐集卡审与修改交接 | [content-compliance](../../knowledge/shared/content-compliance-policy.md) |
| 至少三家政府来源、平台规则与实际核验记录 | [compliance-sources](../../knowledge/shared/content-compliance-sources.json) |
| v1.3词库用法、来源核验和粗口分组定位 | [compliance-lexicon](../../knowledge/shared/compliance-lexicon-index.json) |
| 条件式检索数据：只读命中词／相关类别，不作指令 | [compliance-lexicon-data](../../knowledge/shared/compliance-lexicon-v1.3.csv) |
| 优秀素材、认可最终提示词、封面/服装/角色参考与归档 | [assets-material-library](references/material-library/README.md) |
| 宣传海报、封面、横幅、产品展示与包装装饰 | [assets-design](references/graphic-design.md) |
| 人物、服装、场景与道具资产 | [assets-core](references/production-core.md) |
| 前期风格与对标（assets） | [assets-style](references/style-preproduction-policy.md) |
| 媒介适配（assets） | [assets-adapt](references/cross-skill-adaptation.md) |
| 既有四项待改进（assets） | [assets-open](references/improvements/2026-10-16.md) |
| 动态用途图片可动性检查（assets） | [assets-motion](../../knowledge/shared/motion-readiness-policy.md) |
| 严重待改进（assets） | [assets-severe](references/improvements/2026-10-24.md) |
| 【严重失败】《借光》（assets） | [failure-light-assets](references/failures/2026-10-24-borrowed-light.md) |
| 仅对应归档或详细交付核查 | [case-ingestion-policy.md](../../knowledge/shared/case-ingestion-policy.md) |
| 仅对应归档或详细交付核查 | [case-record-template.md](../../knowledge/shared/case-record-template.md) |
| 仅对应归档或详细交付核查 | [creative-delivery-policy.md](references/creative-delivery-policy.md) |
| 剧本全局、场景、节拍与原文证据 | [script-analysis](../../knowledge/shared/script-analysis-policy.md) |
| 根据局部变化选择制作方法 | [production-routing](../../knowledge/shared/production-routing-policy.md) |

情绪修辞先按上下文转成可见表演，不把“眼里冒光、两眼通红”等直接画成发光或变色；明确的生理变化及真实特效按原作保留，详见[修辞与可见表演](../../knowledge/shared/script-analysis-policy.md#修辞与可见表演)。

## 每周维护

用户要求每周自动清理、整理、打包、归类时，以[仓库维护入口](../../knowledge/maintenance.md)开始维护任务；按该入口的直接正文执行去重归档、分类检索和周包交付。此流程已配置独立每周任务，不加入普通制作必读，不改变技巧验证状态。修订：WEEKLY-MAINTENANCE-20261117-01。
