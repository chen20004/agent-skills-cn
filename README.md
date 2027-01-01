# Agent Skills CN

[![Validate skills](https://github.com/chen20004/agent-skills-cn/actions/workflows/validate.yml/badge.svg)](https://github.com/chen20004/agent-skills-cn/actions/workflows/validate.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE) [English](README.en.md)

面向中文用户的离线技能平台，收录 <!-- BEGIN GENERATED SKILL COUNT -->73<!-- END GENERATED SKILL COUNT --> 个可移植的 Agent 工作流。可以从一句目标开始，也可以按分类浏览完整目录。

## 2.0 功能亮点

- **中英文全文搜索**　用“存钱”“游戏掉帧”等日常说法查找技能，按分类和标签缩小范围。
- **目标推荐**　给出命中词、前置步骤、执行顺序和预计总耗时。
- **场景包**　一次安装短视频创作、毕业论文、期末复习、个人理财、游戏或英语学习所需的技能。支持检查本地改动、更新前备份和回滚。
- **[离线网站](docs/index.html)**　下载后双击打开，按 `/` 搜索，查看详情、跳转关联技能并复制安装命令。无需服务器或外部资源。
- **跨工具导出**　支持 Codex、Claude Code 和 Cursor，随附转换说明。

## 快速开始

解压仓库或进入已有工作副本。工具只使用 Python 3.10+ 标准库，Windows 可将 `python3` 换为 `py -3`。

```bash
python3 tools/skillctl.py search "基金 存钱" --limit 5
python3 tools/skillctl.py recommend "我想做抖音短视频涨粉"
python3 tools/skillctl.py profile show short-video
python3 tools/skillctl.py profile install short-video --to ~/.agent/skills
python3 tools/skillctl.py status --to ~/.agent/skills
python3 tools/skillctl.py export video_script_hooks --format all --to ./exports
```

每个技能的 `SKILL.md` 提供操作流程，`skill.yaml` 提供中英文索引信息。安装和搜索均离线完成。实际执行时，按目标环境核对所需工具、数据和权限。

[使用指南](docs/getting-started.md) · [FAQ](docs/faq.md) · [示例](examples/README.md) · [质量报告](docs/quality-report.md) · [机器可读目录](catalog.json)

## 技能目录

<!-- BEGIN GENERATED SKILL INDEX -->

### 视频制作 (8)

| 技能 | 说明 |
|---|---|
| [多段 AI 视频角色与剧情衔接](skills/ai_video_series_continuity/SKILL.md) | 先锁定人设和每段剧情状态，再抽查首中尾帧，筛掉服装、道具或动作接不上的片段。 |
| [给口播视频配中文字幕](skills/chinese_subtitle_workflow/SKILL.md) | 按原稿把台词拆成每行最多十二个汉字的字幕，逐句对齐音轨并核对数字和专名。 |
| [用 Concat 剪竖屏短片](skills/concat_video_editing/SKILL.md) | 按发布平台和片长安排前三秒、逐段字幕与片尾引导，整理出可在 Concat 复用的剪辑时间线。 |
| [用照片规划数字人口播](skills/digital_human_video/SKILL.md) | 从正面照和声音设定出发，把台词切成短段，先算成本再逐段检查口型和人物外观。 |
| [为视频写配乐需求单](skills/video_music_brief/SKILL.md) | 从画面和情绪推导配乐速度、段落起伏和混音要求，给旁白留出清晰的声音空间。 |
| [按模型写 AI 视频运镜提示词](skills/video_prompt/SKILL.md) | 先拆人物动作节拍，再按模型和生成模式写镜头运动与声音要求，交付可直接粘贴的提示词。 |
| [短视频开场与口播脚本](skills/video_script_hooks/SKILL.md) | 从你的说话习惯出发，用不同公式写出五个开头并打分，再给逐字稿标出留人节点。 |
| [把旁白稿拆成逐镜分镜表](skills/voiceover_storyboard/SKILL.md) | 以录好的旁白为时间基准，逐镜标明画面、动作和字幕，先确认首镜再核对整片。 |

### 自媒体与增长 (10)

| 技能 | 说明 |
|---|---|
| [抖音短视频拆解与选题仿写](skills/douyin_video_teardown/SKILL.md) | 看完一条抖音视频，按时间记录台词和互动数据，整理成十一项拆解卡、复用模板和五个衍生选题。 |
| [把每日热点变成视频选题](skills/hot_topic_briefing/SKILL.md) | 先合并多家来源的同一事件，按两个维度打分写成简报，再把重点事件改成短视频切入点。 |
| [知识型直播带货话术与排期](skills/livestream_sales_kol/SKILL.md) | 评估商品产地和工艺能否讲成故事，再按五步写带货话术并排出逐分钟直播流程。 |
| [从零起号与个人定位访谈](skills/personal_brand/SKILL.md) | 通过七轮访谈确定账号受众、主平台和对标对象，把第一个里程碑与执行承诺写进起号档案。 |
| [追踪海外短视频流行趋势](skills/short_form_trend_research/SKILL.md) | 交叉核对 TikTok、Shorts 和 Reels 的增长信号，把热门形式、声音和标签改成适合自己受众的开场。 |
| [从社媒爆帖和评论找用户需求](skills/social_media_research/SKILL.md) | 以账号常态表现为基准筛出异常热门的帖子，从评论和竞品内容里提炼可执行的运营做法。 |
| [社媒发帖前核对账号与定稿](skills/social_publishing_browser_preflight/SKILL.md) | 先确认浏览器登录的是目标账号，再核对获批文案与素材，发布后回读结果，登录过期就暂停。 |
| [短视频标题封面与涨粉复盘](skills/video_packaging_growth/SKILL.md) | 把标题和缩略图配成一组，结合评论和留存曲线找出优先改动，排出下一周的内容计划。 |
| [给爆款视频打分并重写分镜](skills/viral_video_deconstruction/SKILL.md) | 逐镜记录开头三秒的画面、台词和屏幕文字，从五个维度诊断表现并给出改写脚本。 |
| [小红书选题、笔记与评论运营](skills/xiaohongshu_ops/SKILL.md) | 先确定账号人设与回复口吻，再拆解首页和对标笔记，产出选题、笔记草稿与评论回复。 |

### 研究与写作 (8)

| 技能 | 说明 |
|---|---|
| [方案辩论与双盲审稿](skills/debate_dual_review/SKILL.md) | 让两方先独立评估方案，再交叉复核对方的证据，区分需要二选一的决策和单稿挑错。 |
| [逐条核查网传说法](skills/fact_check_bs/SKILL.md) | 把文章或视频拆成可验证的事实，逐项附上来源和判定，再评估整篇内容的可信度。 |
| [用 Grok 查找 X 上的原帖和反应](skills/grok_x_search/SKILL.md) | 先确认 Grok Build 能用，再只读检索 X 上的公开讨论，回到原帖核对引语和上下文。 |
| [从查资料到定稿的六步写作](skills/human_first_writing/SKILL.md) | 将策划、调研、起草、编辑和核查分给六个角色，依据事实表改掉空话并保留作者口吻。 |
| [近三十天跨平台专题调研](skills/last30days_research/SKILL.md) | 限定最近三十天的时间窗，按真实互动量筛选新闻和社媒讨论，整理一份带出处的研究简报。 |
| [从公开作品提炼人物思维方法](skills/nuwa_thinking_distill/SKILL.md) | 从书籍、访谈和演讲中提取五层思考框架，用它分析指定问题，并区分原话与推断。 |
| [问卷数据清洗、信效度与回归分析](skills/survey_data_analysis/SKILL.md) | 先按编码表清洗答卷并写明剔除规则，再逐维度查信效度，最后做差异、相关与回归并报告效应量。 |
| [论文问卷设计与小样本预测试](skills/survey_questionnaire_pretest/SKILL.md) | 逐题对齐研究维度，拆分诱导或一题多问的表述，再用访谈和试填结果决定哪些题要改。 |

### 学习与考试 (5)

| 技能 | 说明 |
|---|---|
| [把书、课程和播客变成练习卡](skills/content_distill/SKILL.md) | 从原文或逐字稿提取可执行的方法，回查证据并用新情境试用，做成能反复练习的能力卡。 |
| [英语口语定级与情景陪练](skills/english_speaking_practice/SKILL.md) | 用五分钟估计口语难度，在真实场景中逐句纠错和复述，再从错句记录安排下次练习。 |
| [用间隔复习和主动回忆备考](skills/memory_retrieval_learning/SKILL.md) | 按考试日期和每天可用时间排复习间隔，交错练习不同题型，根据回忆成功率调整进度。 |
| [按课件和样卷整理期末考点](skills/source_bound_exam_review/SKILL.md) | 按页标记每条考点的来源，区分老师讲过的内容和补充资料，配上模拟题、详解与考前安排。 |
| [中英论文、文档与字幕翻译](skills/translation_workflow/SKILL.md) | 先锁定专业术语，再分段翻译并检查翻译腔，处理字幕时保留原有时间码。 |

### 理财与消费 (5)

| 技能 | 说明 |
|---|---|
| [AI 会员续费与重复订阅盘点](skills/ai_subscription_audit/SKILL.md) | 按真实使用场景比较各套餐功能和月均费用，列出保留、降级或取消的理由及最晚操作日。 |
| [A 股公司财报与估值研究](skills/ashare_research/SKILL.md) | 核对股票代码，结合现金流、历史估值、同行和公告整理研究笔记，列明风险并仅供学习。 |
| [每月记账与净资产复盘](skills/monthly_money_review/SKILL.md) | 汇总账户余额、负债和分类开支，核对基金净值、存钱进度与资产配置偏差，不代替用户交易。 |
| [从收支到应急金的个人理财规划](skills/personal_finance_planning/SKILL.md) | 先算税后结余和净资产，再排还债、应急金与长期投资的优先顺序，写清目标金额和日期。 |
| [基金与股票持仓提醒清单](skills/price_alert_monitoring/SKILL.md) | 核对每笔持仓代码，事先约定提醒条件，把盘中估值与收盘净值分开写进早晚简报。 |

### 健康与生活 (6)

| 技能 | 说明 |
|---|---|
| [用睡眠和心率数据安排下一周](skills/health_data_review/SKILL.md) | 将睡眠、步数和静息心率等可用数据与个人基线比较，标出变化并据此调整下周活动。 |
| [按人数和忌口安排一周家常菜](skills/home_cooking/SKILL.md) | 根据冰箱存货、人数、过敏原和厨具选择烹饪方法，给出每人用量、做法与一周菜单。 |
| [全屋收纳规划与装修验收](skills/home_organization/SKILL.md) | 先给物品分配收纳位置，再按施工顺序核对报价、合同和验收要点，安排入住后的整理习惯。 |
| [日常纠纷事实整理与合同初查](skills/legal_basics/SKILL.md) | 把纠纷整理成时间线和证据清单，核对合同条款与维权路径，列出需向执业律师确认的问题。 |
| [用 Muse 办理日常琐事](skills/muse_life_skills_cn/SKILL.md) | 把查价保、候补车票、整理账单或找照片拆成三步，并标出需要本人登录或确认的环节。 |
| [用微习惯和思维记录应对拖延与情绪](skills/psychology_habits/SKILL.md) | 把目标缩成两分钟能开始的行动，用思维记录区分事件、想法与感受，每周回看反复卡住的地方。 |

### 旅行与摄影 (3)

| 技能 | 说明 |
|---|---|
| [摄影比赛选片与投稿核对](skills/photo_contest_submission/SKILL.md) | 从原图 EXIF 和赛事规则确认资格，分配各组名额，按规格导出副本并记录作品编号与状态。 |
| [旅行与街拍构图、用光和选片](skills/photography_composition/SKILL.md) | 从主体与杂物入手，按现场光线和焦段安排拍摄，给出人像、街景或美食照片的取舍与修改建议。 |
| [旅行路线与当地美食攻略](skills/travel_food_planning/SKILL.md) | 结合出行日期、预算和忌口，把交通、景点、美食和备选地点排进逐日行程表。 |

### 游戏与硬件 (12)

| 技能 | 说明 |
|---|---|
| [游戏启动器分支对比与隔离试用](skills/game_launcher_fork_trial/SKILL.md) | 先备份存档、核对版本来源与文件哈希，再在独立目录同场景测帧时间和显存，判断是否切换。 |
| [从日志定位游戏模组闪退](skills/game_mod_troubleshooting/SKILL.md) | 读崩溃日志和生效配置，逐一排查按键冲突、缓存与显存，在原来出错的场景验证修复。 |
| [游戏联机延迟与丢包排查](skills/game_network_latency_triage/SKILL.md) | 先分清卡顿来自本地无线、宽带、服务器还是帧率，用带时间戳的延迟、抖动和丢包测量定位后再改设置。 |
| [游戏性能基准测试与帧时间对比](skills/game_performance_benchmarking/SKILL.md) | 固定路线先热身再测帧时间，用 1% low 和多次中位数对比驱动、启动器或画质设置，结论可复现。 |
| [低掉帧游戏录屏与精彩片段剪辑](skills/game_recording_workflow/SKILL.md) | 按显卡挑编码器，分轨录音并设置回放缓冲，用一分钟压力场景估算掉帧和磁盘用量再裁竖屏。 |
| [游戏存档备份、迁移与恢复](skills/game_save_backup/SKILL.md) | 找全本地存档并校验副本，先处理云同步冲突，再用空槽恢复并进游戏核实进度。 |
| [排查着色器卡顿与显存爆满](skills/game_shader_cache_tuning/SKILL.md) | 在同一路线比较帧时间和低帧表现，分清编译卡顿、显存不足与算力瓶颈，再决定是否重建缓存。 |
| [显卡驱动更新与回滚决策](skills/gpu_driver_update_rollback/SKILL.md) | 先记录能用的驱动版本并写明更新理由，再从官方渠道安装、用同一场景复测，出现退化就按预备路径回滚。 |
| [规划游戏键位并排除冲突](skills/key_binding_design/SKILL.md) | 按步行、驾驶等场景列出动作和常用按键，扫描重复绑定，备份配置后逐项在游戏里验证。 |
| [开放世界游戏画质与帧率调优](skills/open_world_graphics_tuning/SKILL.md) | 固定一条驾驶路线，按分辨率和显存预算逐组调整人群、超分与光追，记录稳定帧率的设置。 |
| [按预算出装机清单并核对兼容性](skills/pc_build_config/SKILL.md) | 根据用途选齐处理器、显卡和其余配件，逐件核价并核对接口、机箱空间和供电。 |
| [电脑过热降频与风扇调校](skills/pc_thermal_tuning/SKILL.md) | 记录同一负载下的温度、频率和功耗，从清灰与风道开始调整，再对照复测数据判断改善幅度。 |

### 办公与职场 (6)

| 技能 | 说明 |
|---|---|
| [成套图文封面与内页设计](skills/cover_poster_design/SKILL.md) | 从一句简报扩展出每页一个重点的大纲，先定封面，再统一内页的配色、字体和版式。 |
| [制作可编辑的汇报与答辩 PPT](skills/dashi_ppt/SKILL.md) | 从材料和听众需求选定主题，先排每页论点再编排图文，按需交付可编辑 PPTX、HTML 或 PDF。 |
| [按读者问题选图并校对数据](skills/data_visualization/SKILL.md) | 分清趋势、对比、排名等表达目标，选最简明的图表，并在绘制前统一刻度、配色和数值口径。 |
| [演讲稿组织与计时彩排](skills/public_speaking/SKILL.md) | 围绕一条主线安排三个论点，打磨开场和收尾，再用计时排练检查听众注意力与现场应对。 |
| [用 Python 批量处理办公文件](skills/python_office_automation/SKILL.md) | 先在副本上清点表头、公式和行数，再用可审阅的小脚本处理 Excel、Word 或 PDF 并核对输出。 |
| [按岗位改简历与模拟面试](skills/resume_interview/SKILL.md) | 从招聘要求反查经历证据，用成果改写简历要点，再练习技术题、行为题与薪资沟通。 |

### 开发与 AI 工具 (10)

| 技能 | 说明 |
|---|---|
| [排查陌生登录和应用授权通知](skills/account_security_notice_triage/SKILL.md) | 对照通知时间、近期注册记录和授权范围判断风险，按严重程度列出撤销授权与恢复账号的操作。 |
| [AI 模型权益核查](skills/ai_model_entitlement_check/SKILL.md) | 订阅或启用 AI 模型前先核地区、套餐渠道、计费路径、额度与验证门槛，分清能选到模型和真正有权益。 |
| [查找、筛选与安装 Agent 技能](skills/find_skills/SKILL.md) | 先弄清任务和运行环境，再对比技能目录与公开项目，核验来源和质量后说明如何适配 Muse。 |
| [核实免费 API 签到额度能否使用](skills/free_api_credit_checkin/SKILL.md) | 逐站核对模型权限和客户端支持，先验证能用的额度，再按到期顺序整理余额和使用优先级。 |
| [给智能体循环设置停止条件](skills/loop_engineering/SKILL.md) | 按任务选择循环方式，在运行前限定次数与成本，分开生成和评估角色并保留检查记录。 |
| [远程操作电脑前检查权限与连接](skills/paired_pc_task_preflight/SKILL.md) | 先实测截图、输入和本地硬件访问能力，说明操作上限，再分层排查休眠、网络或服务导致的掉线。 |
| [用示例和失败案例改进提示词](skills/prompt_engineering/SKILL.md) | 选取真实输入输出示例，分层写清目标、格式和异常处理，用同一组案例比较修改效果。 |
| [把常用工作流写成 Agent 技能](skills/skill_creator/SKILL.md) | 从真实对话提取触发条件、步骤与交付格式，起草技能后用正反例改进描述和触发准确度。 |
| [交付前核对脚本、配置与按键映射](skills/validate_user_run_config/SKILL.md) | 从原配置或官方说明确认映射，扫描成品中的重复绑定和模组冲突，附上安装路径与恢复办法。 |
| [从公开网页整理结构化数据](skills/web_scraping_scrapling/SKILL.md) | 先明确要采集的页面和字段，保留来源与采集日期，重复任务再整理成可供审阅的采集脚本。 |

<!-- END GENERATED SKILL INDEX -->

## 安装与兼容性

单独安装可运行 `python3 tools/skillctl.py install pc_build_config --to ~/.agent/skills`。安装器写入 `skills.lock.json`，更新前备份旧目录，卸载时保护未登记的文件。手动复制的目录可用 `update` 纳入管理。

| 环境 | 使用方式 |
|---|---|
| Muse | 将技能目录放入自定义技能位置，按工具权限调整工作流。 |
| Codex | 导出 `AGENTS.md` 索引和对应 Markdown 正文。 |
| Claude Code | 导出带名称和描述的 `.claude/skills/<name>/SKILL.md`。 |
| Cursor | 导出按需加载的 `.cursor/rules/<name>.mdc`。 |
| 其他 Agent | 用 `catalog.json` 定位工作流，按需加载 `search-index.json`。 |

## 维护方式

按[技能编写指南](docs/authoring-a-skill.md)维护技能卡和正文。用 `python3 tools/build_catalog.py` 生成索引和网页数据，用 `python3 tools/quality_report.py` 刷新报告。CI 执行结构校验、生成文件检查及原有单元测试。详见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 许可

原创内容以 [MIT License](LICENSE) 发布。引用的上游项目及其商标、方法与素材归各自作者所有，来源见 [ATTRIBUTION.md](ATTRIBUTION.md)。
