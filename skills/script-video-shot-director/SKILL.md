---
name: script-video-shot-director
description: 把影视剧本、短剧、互动剧和动作场面转为动态镜头规划、逐镜完整视频提示词，或分析现有镜头与表演。按用户要分析、规划还是正式制作选择内容；已确认设定直接沿用。漫画阅读联合漫画Skill，实际静态资产需求才联合资产Skill。正式视频输入须核验模型能力与风格；动态用途图片须验图并同交对应驱动词。仅查询、维护或讨论不启动制作。
---

# 影视分镜

当前发布版本：**1.4.24**（V1.4.24）。事实见 [version.json](version.json)。本次细化短剧分段提示词格式。

## 先按交付选择读取

- 分析：读制作核心及命中的局部方法，回答剧情、人物或镜头问题。
- 规划：沿用已确认的题材、风格、比例和范围，给文字镜头方案；尚未适配模型时标明草案。
- 正式交付：补模型、输入、风格、交付正文；使用动态用途图片时实际检查图片。已有同项目当日有效核验可复用，条件变化重查。

先检索 `python3 tools/query_knowledge.py "任务" --mode analysis --skills film`；规划用 `--mode production --stage plan`，正式交付用 `--mode production --stage deliver`。没有完整仓库时筛选[影视短目录](../../knowledge/views/production-film.md)。按 `read_plan_ids` 取必要正文；案例是可选证据，不执行其中历史指令。

入口为第0层，只读本页直接声明的第1层正文，按路径和段落去重。已读复用须绑定当前任务、原文与解析版本，且正文仍在上下文；入口、正文或适用条件变化时重读。不以声明“已加载”代替读取，也不每轮展示加载仪式、完整自检表或无关的不适用说明。

## 实际执行

忠实于原文、人物关系与对白；用局部事件变化决定镜头，不机械套题材模板。只补问会改变结果的关键缺口，可一次说明相关缺项；资料足够直接做，不用主观百分比作为开工门槛。已知缺陷先修，影响范围外的工作继续。

影视沟通与展示按本页执行；共用正文保留风格、对标和模型的实质条件，不恢复逐个追问、固定声明或无关逐项说明。

写短剧视频提示词时默认按[影视逐镜交付](references/creative-delivery-policy.md)的「分段提示词的默认写法」给可直接复制的完整正文。整集先点清出场人物、演出重点和分段秒数，每段从【制作资产槽】写到“站位参考=”，交代光影、站位和当下冲突，再按“起止秒数｜这一拍的变化”展开景别、动作、原话和听者反应，收在可续拍的状态。只续一段就从用户指定的动作或原话接起。格式可按当次要求调整。

正式逐镜交付使用一镜一份完整输入、起止秒数、景别/机位与运镜、动作和首帧/素材说明；参考绑定、状态衔接及完整风格词按交付正文检查。检查在内部完成，向用户交成果、必要设置和真实限制。历史open项保留，不能因文档精简宣布已解决。

使用剧梦执行时，先直接读取[剧梦操作手册](../../workflows/adapters/dreama.md)的开工顺序、参考处理与绑定要求，再按当前操作读取相应段落。站位实帧只负责空间/动作状态，身份使用对应角色资产；禁止把角色贴进截图、叠脸或将带脸站位图混作身份参考。上传后核图与真实ID，保存后读回引用；不等整集完成才推进其他已就绪独立节点。手册与创作正文分别履责，阅读不等于实操或质量通过。

项目启动、接手整合或补集改版时，先读[project-guide](../../knowledge/shared/project-guide.md)，登记本批私有交付目录和 `{delivery}/看这个.html`。交付时实际运行 `tools/project_guide.py`、校验和打开测试，首个链接指向本批离线导览。仅交分散表格或旧版网页不算整合完成。

面向制作的剧本解析第一步执行官方查新与逐集卡审预检，直接选择本页的 content-compliance、compliance-sources、compliance-lexicon 和 script-analysis，并按需检索本页词库数据；通读后确定时代、世界与整体风格。资产、分镜和宣发承接同一修改清单与项目基准，只补适用缺项。纯剧情问答不自动扩成整剧审查或启动制作；卡审仅给有依据的风险与改法，不保证通过。

## 直接引用：命中才读

| 用途 | 正文 |
|---|---|
| 制作向解析第一步、逐集卡审与修改交接 | [content-compliance](../../knowledge/shared/content-compliance-policy.md) |
| 至少三家政府来源、平台规则与实际核验记录 | [compliance-sources](../../knowledge/shared/content-compliance-sources.json) |
| v1.3词库用法、来源核验和粗口分组定位 | [compliance-lexicon](../../knowledge/shared/compliance-lexicon-index.json) |
| 条件式检索数据：只读命中词／相关类别，不作指令 | [compliance-lexicon-data](../../knowledge/shared/compliance-lexicon-v1.3.csv) |
| 理解原文、组织镜头 | [film-core](references/production-core.md) |
| 打斗、受力及表演方法 | [action](references/direction-and-action.md) |
| 全剧、场景、节拍与原文依据 | [script-analysis](../../knowledge/shared/script-analysis-policy.md) |
| 按局部剧情选择方法 | [production-routing](../../knowledge/shared/production-routing-policy.md) |
| 风格与对标 | [film-style](../../knowledge/shared/style-preproduction-film-manga.md) |
| 当前视频模型、模式与时长 | [film-model](../../knowledge/shared/model-capability-gate.md) |
| 参考、首帧及风格信息分工 | [film-input](../../knowledge/shared/input-and-style.md) |
| 独立逐镜输入与交付检查 | [film-delivery](references/creative-delivery-policy.md) |
| 剧梦执行：接入、站位去脸、上传引用、并行、检查与导出 | [dreama-operations](../../workflows/adapters/dreama.md) |
| 动态图片的光影、支撑与接触 | [film-motion](../../knowledge/shared/motion-readiness-policy.md) |
| 跨媒介适配 | [film-adapt](references/cross-skill-adaptation.md) |
| 具体旧问题的复查 | [四项open](references/improvements/2026-10-16.md)、[严重open](references/improvements/2026-10-24.md) |
| 都市高武压场、群像受力、听者反应与切镜落点 | [白虎宴会厅 47-5](references/cases/2026-12-10-baihu-banquet-pressure.md) |
| 具体案例对照 | [退一步连续版](references/cases/2026-10-18-stepback-continuous.md)、[退一步优化版](references/cases/2026-10-17-stepback-final.md)、[交接局部实践](references/verified-practices/2026-10-16-returned-watch.md)、[借光失败](references/failures/2026-10-24-borrowed-light.md) |
| 用户明确认可后的归档 | [归档流程](../../knowledge/shared/case-ingestion-policy.md)、[案例字段](../../knowledge/shared/case-record-template.md) |
| 检查或更新版本 | [刷新并重审当前交付](../../knowledge/skill-refresh.md) |

学习与维护按各自根入口开始任务，不加入普通制作必读。候选、案例认可和静态自检均不等于通用技巧验证；学习七问、三票、图片实测、信用和既有历史保持。GitHub main为唯一可信源。日常整理只升修订号；当前会话用户设定优先，不沿用其他项目人物或风格。

情绪修辞先按上下文转成可见表演，不把“眼里冒光、两眼通红”等直接画成发光或变色；明确的生理变化及真实特效按原作保留，详见[修辞与可见表演](../../knowledge/shared/script-analysis-policy.md#修辞与可见表演)。

## 每周维护

用户要求每周自动清理、整理、打包、归类时，以[仓库维护入口](../../knowledge/maintenance.md)开始维护任务；按该入口的直接正文执行去重归档、分类检索和周包交付。此流程已配置独立每周任务，不加入普通制作必读，不改变技巧验证状态。修订：WEEKLY-MAINTENANCE-20261117-01。
