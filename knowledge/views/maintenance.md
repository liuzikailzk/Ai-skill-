# maintenance 短目录

只作定位，不替代正文。先按任务资格与适用条件筛选，候选与案例不自动成为制作规则。

| ID | 用途 | 定位 |
|---|---|---|
| learning | existing_rule；学习审计制度与三票门槛；七问贯穿学习全程，执行细则由根入口直接加载；不扩大普通制作。 | knowledge/shared/learning-policy.md |
| news | existing_rule；管理任务按需读取；不作为每次普通制作的默认前置。 | knowledge/shared/ai-news-policy.md |
| report | existing_rule；每日八模块完整交付；七问逐项记录判断、证据/未知原因、结论影响与动作，不以报告齐全替代方法验证。 | knowledge/shared/daily-report-template.md |
| credit | existing_rule；管理任务按需读取；不作为每次普通制作的默认前置。 | skills/script-video-shot-director/references/credit-policy.md |
| save | existing_rule；管理任务按需读取；不作为每次普通制作的默认前置。 | knowledge/shared/dual-save-policy.md |
| pending | existing_rule；管理任务按需读取；不作为每次普通制作的默认前置。 | knowledge/shared/pending-review-policy.md |
| joint | existing_rule；所有图片相关学习先用内置工具生成、看图评价与定向修正；保留失败，文本不顶实测，不自动入库。 | knowledge/shared/joint-visual-reproduction-policy.md |
| ingest | existing_rule；管理任务按需读取；不作为每次普通制作的默认前置。 | knowledge/shared/case-ingestion-policy.md |
| versions | existing_rule；固定V1.次.修；日常整理只升修订号，9后到10；次版本需实测新能力与原审核、人类确认。 | registry/version-policy.json |
| cleanup | existing_rule；仅处理具备最终决定的过期候选；不按年龄自动拒绝。 | pending-review/cleanup-policy.json |
| curriculum | existing_rule；原04:00任务与A/B轮换保持；新增方向以观影为主、GitHub低频且优先当前制作问题。每次落到下一次制作的具体选择；区分完整观看/抽帧、辅助测试/业务测试，重复原则只留案例，未完成如实标注。 | knowledge/curriculum.json |
| skill-refresh | existing_rule；实际读取固定commit，相关规则更新即重审全部当前交付；旧基线未知也重审；保留项目事实并交完整新版。 | knowledge/skill-refresh.md |
| film-delivery | user_control_rule；短剧分段提示词与逐镜交付。每段可独立复制，从资产槽和起始站位写到分秒表演、原话、反应切点与镜尾衔接。内有完整短例。 | skills/script-video-shot-director/references/creative-delivery-policy.md |
| manga-delivery | user_control_rule；用户交付规则：一镜一块完整词、参考绑定、起止状态与时长检查；不代表视频效果已验证。 | skills/manga-reasoning-storyboard/references/creative-delivery-policy.md |
| assets-design | user_control_rule；用户职责规则：海报/封面/展示图及卡片/装饰的文案、版式、尺寸和素材交付检查；不套影视基础素材限制，效果待实际验证。 | skills/script-visual-assets/references/graphic-design.md |
| learning-reasoning | existing_rule；学习全程必读：定义主张与基线，逐问给判断、证据或缺口、结论影响和动作；保留反例、三票及预算，不扩大普通制作审计。 | knowledge/shared/learning-reasoning-policy.md |
| workflow-overview | source_note；独立编排、项目错题本与结项回传入口；回顾好坏反馈、认可原词和资产，交指定主脑审核，不赋予普通项目共享写权限。 | workflows/README.md |
| workflow-scene-method | source_note；跨软件方法记录：检查首镜、传递实际状态、按依赖续拍；未宣称所有平台验证。 | workflows/methods/scene-continuity.md |
| workflow-s7-continuity | user_accepted_partial；用户认可局部流程：固定状态复用基准、变化后更新；全片及声音终审未完成。 | workflows/cases/2026-11-17-season7-continuity.md |
| workflow-s7-failures | failure_case；保存输入矛盾、旧参考带回离场人、两桌合并等失败及处理边界，不把局部修正写成全片通过。 | workflows/cases/2026-11-17-season7-failures.md |
| weekly-maintenance | user_control_rule；整理已保存成果、去重归档、多标签检索与校验周包；默认周日早上执行，原始记录和候选状态保留。 | knowledge/shared/weekly-maintenance-policy.md |
| workflow-s7-retrospective-20261118 | failure_case；追加19项问题与限定解决状态，包含11—20集及11集修正反证；实帧引用已验证，内容验收仍不稳定、制作暂停，非全片认可。 | workflows/cases/2026-11-18-season7-retrospective.md |
| workflow-bianguan4-casebook-20261121 | failure_case；57项按集镜、问题标签及复查范围归档。含151夺刀判退、169对镜说话、161误绑图和音色、183三人站位与返工新错。 | workflows/cases/2026-11-21-bianguan4-casebook.md |
| workflow-project-index | source_note；按剧名/编号路由至最新错题本；保留医神切碎、大脸、节奏与交付未决，素材齐备和成片验收分列，不跨项目复用身份、预算及认可。 WF05为《仙帝归位她悔断肠》，制作中。 | workflows/cases/project-index.md |
| workflow-s7-feedback-20261121 | failure_case；追加24条反馈位置与8个典型案例；旧抽查漏项重开、对话四种职责、实际状态引用、63集授权边界及修后回归，未声称新修复。 | workflows/cases/2026-11-21-season7-feedback-supplement.md |
| workflow-baling-dahun-feedback-20261124 | failure_case；第76集徒手改拍与身份复发、51—54语速及镜头接点、后段有脸参考冲突、【中】【下】齐镜但未听审；G01—G07局部做法，B01—B11错题候选与证据边界。 | workflows/cases/2026-11-24-baling-dahun-feedback.md |
| workflow-yishen-casebook-20261129 | failure_case；用户指出切碎、大脸、反应与节奏问题；7项限定做法和Y01—Y16错题，保留站位/衣体/持物、导演文字进音轨、选版与QA旧帧、编号合并和交付状态边界；未重新制作或全批终审。 11月30日追加R02原231—235定点复核入口，原错误状态保留。 | workflows/cases/2026-11-29-yishen-production-casebook.md |
| workflow-xiandi-guiwei-wf05 | source_note；在制项目。已选提示词与后续修订、角色反应和镜头问题。本轮整体75分。 | workflows/cases/2026-12-10-xiandi-guiwei-production.md |
| workflow-yishen-cut-review-20261130 | failure_case；用户四条反馈与六份重排文件的974帧取样、四处局部加密和ASR定位；给出长短镜、近轴大脸及同场任务记录，区分画面切换与断音，未修复或实际听审。 | workflows/cases/2026-11-30-yishen-231-235-cut-review.md |
| workflow-dreama-operations | user_control_rule；统一已有剧梦操作：项目/集镜ID、正确实帧、去脸验图、上传查回、真实绑定、独立节点并行、选版导出和故障恢复；历史操作与当前帮助验证分开记录。 | workflows/adapters/dreama.md |
| assets-material-library | user_control_rule；用户认可原词原样收录，提示词优先；必要典型设计可登记压缩例图，保留用途、来源和认可。普通项目候选包交指定主脑。反推稿不自动转正。 | skills/script-visual-assets/references/material-library/README.md |
| workflow-project-closeout | source_note；回顾整段可访问会话；好坏反馈、认可原词及封面/场景/人设/服装进项目包，必要典型例图可附；主脑统一审核入库，普通项目不改共享仓库。 | workflows/templates/project-closeout-prompt.md |
| workflow-wudao-zhicheng-wf05-r02 | source_note；本剧当事反馈。按集镜区分认可、判退与待验，链接素材库正式七人封面、提示词及对标。 | workflows/cases/2026-12-14-wudao-zhicheng-casebook.md |
