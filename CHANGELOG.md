# Changelog

## Unreleased

### 问卷分析引擎

- 新增 `tools/survey_analyze.py`，`survey_data_analysis` 技能的可执行实现：纯标准库读问卷 CSV（UTF-8/GB18030）与 JSON 编码表，按预写规则清洗并逐条给出剔除理由（缺失选项不按中间分、反向题编码），逐维度 Cronbach's α、KMO/Bartlett/探索性因子分析（样本不足降级明说）、Pearson/Spearman 相关、OLS 回归含 VIF 与残差粗检、Welch t/ANOVA 分组差异，输出三线表中文 HTML 报告与全部结果表 CSV，每个分析报告实际样本量。配套 `docs/survey-analysis.md` 与已知真值单元测试，技能总数保持 70。

### 技能平台 2.0

- 为 68 个技能补齐双语元数据、标签、难度、预计耗时、相关技能与前置关系，重组为十类，旧分类查询保留原成员。
- 从技能卡和正文生成目录、内容摘要、倒排索引、双语 README 索引与离线网页数据，CI 检查生成结果是否过期。
- 新增中英混合 BM25F 检索、自然语言推荐、前置排序和六个有序场景包。
- 安装写入逐文件锁记录，提供状态查询、更新备份、回滚和受保护的卸载。支持导出到 Codex、Claude Code 和 Cursor。
- 新增单文件中文站点与静态质量报告，覆盖六项结构评分、正文相似度、分类均衡度和孤儿技能。

### 技能与示例

- 新增技能 `ai_model_entitlement_check`（AI Model Entitlement Check，共 73 个技能）：订阅或启用 AI 模型前把“模型存在、套餐包含、账号与地区有资格、目标客户端能花费”四件事分开核查，计费路径追踪到实际扣款账户并点名单独计费的云服务，升级先算清放弃的免费期与额度，额度单位/重置/耗尽行为在首次花费前说明，余额先在受支持客户端用一个真实小任务证明能花；中转测试只能证明可达与可用，不能证明模型身份，不以旗舰价为未经证明的名字付费。

- 新增技能 `gpu_driver_update_rollback`（GPU Driver Update and Rollback，共 72 个技能）：驱动更新先写明要解决的具体问题与成功标准、记录当前可用版本并备好官方旧版安装包再动手，只从厂商（或笔记本厂商）官方渠道下载并核对已知问题，干净安装只留给损坏安装或换品牌，更新后等着色器缓存预热完再用同一场景同设置复测帧时间与 1% low，达不到预写标准就按预备路径回滚并固定已知可用版本，不因版本号更新而更新。

- 新增技能 `game_network_latency_triage`（Game Network Latency Triage，共 71 个技能）：联机卡顿先用帧率与延迟双浮层分清渲染问题还是网络问题，再以路由器、公共节点、游戏服务器三点带时间戳的延迟/抖动/丢包测量定位故障层，有线对照与上行 bufferbloat 检查在付费加速器或宽带升级之前，NAT 只在组队/语音症状匹配时处理，每项改动以同口径复测决定去留。

- 新增技能 `survey_data_analysis`（Survey Data Analysis，共 70 个技能）：先冻结原始导出并按编码表写明剔除规则再清洗答卷，反向题复核后逐维度报告信度、按样本量决定效度检验层级，差异/相关/回归均查假设并报告效应量，模拟数据只测代码不入结果。

- 新增技能 `game_performance_benchmarking`（Game Performance Benchmarking，共 69 个技能）：对比驱动、启动器、画质预设或硬件前先固定测试路线并跑热身轮排除着色器编译干扰，记录帧时间与 1% low、每组至少三次取中位数，帧生成与超分单独标注，判定阈值在测试前写明。

- 新增技能 `game_launcher_fork_trial`（Game Launcher Fork Trial，共 68 个技能）：社区分支/继任启动器先核来源与哈希、与已知可用版分目录试用，存档与按键先备份、同一场景同口径测帧时间与显存后再决定切换、留守或等反馈，不覆盖唯一能玩的安装。

- 新增技能 `paired_pc_task_preflight`（Paired PC Task Preflight，共 67 个技能）：操作用户配对电脑前先实测控制/截图/按键原语并在首条回复说清上限，管理员窗口、按键只能点按、云浏览器够不到本地硬件等限制不靠重试硬闯；远程连接掉线按睡眠/网络/服务分层诊断，私钥与临时远控密码不经聊天传递。

- 新增技能 `ai_video_series_continuity`（AI Video Series Continuity，共 66 个技能）：多段 AI 视频先锁角色表与逐段故事状态、提示词逐字复用角色描述，每段抽首/中/尾帧核对人物、发型、服装与道具后才拼接，漂移段重生成不靠快剪遮盖。

- 新增技能 `survey_questionnaire_pretest`（Survey Questionnaire Design and Pretest，共 65 个技能）：先把构念映射到题项、逐题排查双重问题与诱导性措辞，再用目标人群出声思考与小规模预测试验证；活问卷先复制再改、逃逸选项标为非评分，模拟答卷只测逻辑不入数据。

- 新增技能 `source_bound_exam_review`（Source-Bound Exam Review，共 64 个技能）：从用户自己的课件、教材版次或样卷做期末复习，每条内容标注来源（课件页码/样卷/补充/未核实），补充内容不冒充已确认考点，新课件到齐后逐条对账并退役旧版。

- 新增技能 `game_shader_cache_tuning`（Game Shader Cache and VRAM Tuning，共 63 个技能）：先用可重复路线与 1% low 区分着色器编译卡顿、显存不足与算力饱和，再决定是否重建缓存，并按显存预算分配纹理与光追设置。

- 新增技能 `free_api_credit_checkin`（Free API Credit Check-In，共 62 个技能）：免费 API 额度先证明能在受支持客户端真实花费、再每日签到累积；报告按到期顺序给出今日先花顺序，余额不等于可用价值。

- 新增技能 `account_security_notice_triage`（Account Security Notice Triage，共 61 个技能）：陌生应用授权/登录通知先识别应用、核对近期注册与授权范围，再按证据分级撤销与恢复，不先下“账号被盗”结论。另修复 README 中文版 3 行技能索引落在许可段之后、表格外的问题。

- 新增技能 `english_speaking_practice`（English Speaking Practice，共 60 个技能）：先做 5 分钟定级映射到托业/雅思难度带，再按场景角色扮演、逐句纠错并复现错题，升级以两场干净场景为准。

- 新增技能 `photo_contest_submission`（Photo Contest Submission，共 59 个技能）：先从原图 EXIF 核对参赛资格，再在规则内填满名额与类别，提交后逐条回读条目编号与状态。

- 新增技能 `game_recording_workflow`（Game Recording and Short Clip Workflow，共 58 个技能）：按 GPU 选编码器与码率、分轨录音、回放缓冲与竖屏短片裁剪，录前做 60 秒压力测试。

- 新增两个 worked example（game_mod_troubleshooting、ai_subscription_audit，共 7 个）；README 增加快速演示段。

- 新增技能 `ai_subscription_audit`（AI Subscription Audit，共 57 个技能）。

- 新增技能 `pc_thermal_tuning`（PC Thermal Tuning，共 56 个技能）。

- 新增技能 `key_binding_design`（Key Binding Design，共 55 个技能）。

- 新增技能 `key_binding_design`（Key Binding Design，共 55 个技能）。

- 新增技能 `game_save_backup`（54 个技能）；三个中文优先技能补英文摘要；`skillctl` 新增 `categories` 命令；新增 examples 索引与 docs/troubleshooting.md。

- 新增技能 `open_world_graphics_tuning`（开放世界游戏画质调校，53 个技能）；校验器新增 README.en 索引、描述长度与 catalog/skill.yaml 一致性检查；新增 SUPPORT.md 与 issue 模板配置。

- `skillctl` 新增 `update` 命令（刷新已安装技能，未安装时拒绝并提示先 install），补测试；新增两个 worked example（video_script_hooks、monthly_money_review）；README 增加 last-commit 与 release 徽章。

- 新增项目落地页 `docs/index.html`（GitHub Pages）、`.editorconfig` 与 `.gitattributes`。

- 新增 `AGENTS.md`（供 Codex 等编码 Agent 阅读的仓库维护规范）、`CITATION.cff` 与 `Makefile`；README 增加结构图与兼容性表，英文 README 补全技能索引。

- 新增技能 `game_mod_troubleshooting`：从日志与配置文件排查 mod 游戏崩溃、着色器卡顿与按键冲突，改前备份、逐项验证。技能总数 52。

- 新增 `tools/skillctl.py`：列出、搜索、查看与安装技能。
- 新增 `catalog.json` 机器可读索引，校验工具同步检查其与技能目录一致。
- 新增英文 README、快速开始/编写指南/FAQ 文档、3 个 worked examples、ROADMAP、SECURITY 与 issue/PR 模板。

## v0.1.0 — 2026-12-16

- 首个公开版本：51 个 Agent 技能，覆盖创作、研究、理财、健康、旅行与办公自动化。
- 新增 `tools/validate_skills.py` 结构校验工具与单元测试，CI 自动运行。
