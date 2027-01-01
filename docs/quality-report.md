# 技能质量报告

共 73 个技能，平均覆盖 4.08 / 6 项，六项齐全 20 个。平均篇幅 3540 个非空白字符。高相似技能对 0 组，无入站引用的技能 4 个。

## 完整度判定

只分析 SKILL.md。剔除来源导语、工具与参考附录，按中英文小节标题和正文中的动作词识别信号，每项 1 分。篇幅包含标题和 Markdown 标记，不计空白。✓ 表示命中，— 表示未识别，需人工复核。分数反映结构覆盖，不衡量专业结论是否正确。

| 项目 | 判定依据 | 命中数 |
|---|---|---:|
| 触发场景 | 适用情境、路由条件或触发句 | 32/73 |
| 输入清单 | 输入、简报、澄清小节或明确的多项提问 | 46/73 |
| 编号步骤 | 至少出现第 1、2 步或中文第一、第二阶段 | 25/73 |
| 验证检查 | 核对、比对、验收或复测动作 | 69/73 |
| 交付形态 | 明确的输出段落或交付文件、表格、简报等动作 | 54/73 |
| 红线 | 禁止操作、限制、风险或停止条件 | 72/73 |

## 分类均衡度

各类平均 7.3 个，最少 3 个，最多 12 个。变异系数为 0.363（总体标准差除以均值，越接近 0 越均衡）。

| 分类 | 技能数 | 占比 |
|---|---:|---:|
| 视频制作 | 8 | 11.0% |
| 自媒体与增长 | 10 | 13.7% |
| 研究与写作 | 8 | 11.0% |
| 学习与考试 | 5 | 6.8% |
| 理财与消费 | 5 | 6.8% |
| 健康与生活 | 6 | 8.2% |
| 旅行与摄影 | 3 | 4.1% |
| 游戏与硬件 | 12 | 16.4% |
| 办公与职场 | 6 | 8.2% |
| 开发与 AI 工具 | 10 | 13.7% |

## 孤儿技能

没有其他技能通过 related 或 requires 指向下列技能。

- [ai_model_entitlement_check](../skills/ai_model_entitlement_check/SKILL.md)
- [game_network_latency_triage](../skills/game_network_latency_triage/SKILL.md)
- [gpu_driver_update_rollback](../skills/gpu_driver_update_rollback/SKILL.md)
- [survey_data_analysis](../skills/survey_data_analysis/SKILL.md)

## 正文相似度

对 2,628 对正文计算 TF-IDF 余弦相似度。去除来源导语、URL、通用连接器及尾部参考段，沿用检索分词，忽略单字符、纯数字和覆盖率 ≥ 80% 的词。词频用 1 + ln(tf)，逆文档频率用 1 + ln((N + 1)/(df + 1))，向量按 L2 归一化。

相似度 ≥ 60% 的 0 对列为高相似项。下面列出最接近的五对，仅供对照。

| 技能 A | 技能 B | 余弦相似度 |
|---|---|---:|
| [game_performance_benchmarking](../skills/game_performance_benchmarking/SKILL.md) | [game_shader_cache_tuning](../skills/game_shader_cache_tuning/SKILL.md) | 43.25% |
| [game_launcher_fork_trial](../skills/game_launcher_fork_trial/SKILL.md) | [gpu_driver_update_rollback](../skills/gpu_driver_update_rollback/SKILL.md) | 38.35% |
| [game_shader_cache_tuning](../skills/game_shader_cache_tuning/SKILL.md) | [open_world_graphics_tuning](../skills/open_world_graphics_tuning/SKILL.md) | 37.84% |
| [chinese_subtitle_workflow](../skills/chinese_subtitle_workflow/SKILL.md) | [voiceover_storyboard](../skills/voiceover_storyboard/SKILL.md) | 36.99% |
| [survey_data_analysis](../skills/survey_data_analysis/SKILL.md) | [survey_questionnaire_pretest](../skills/survey_questionnaire_pretest/SKILL.md) | 36.61% |

## 优先改进的十个技能

按完整度从低到高选取，同分按英文名升序。建议补齐以下未识别的结构，已有零散内容可直接归并。

### 从收支到应急金的个人理财规划 · [personal_finance_planning](../skills/personal_finance_planning/SKILL.md) · 1/6

- **触发场景**　区分首次梳理家庭现金流与已有预算的月末对账，后者可直接转到 monthly_money_review。
- **输入清单**　把税后收入、近 30 天支出、资产余额、债务利率和最低还款额放进同一张采集表，标明币种和日期。
- **编号步骤**　将现金流、净资产、债务、应急金、投资教育编为五步，标出已完成项目如何跳过。
- **验证检查**　核对结余是否等于收入减支出，复算净资产并排除账户间转账造成的重复入账。
- **交付形态**　给出月度收支表和目标表样例，每项列当前值、目标值、缺口和下次复盘日。

### 旅行与街拍构图、用光和选片 · [photography_composition](../skills/photography_composition/SKILL.md) · 1/6

- **触发场景**　用同一街景举出拍前选机位、拍后点评和组照选片三种入口，区分各自任务。
- **输入清单**　拍前收集拍摄主体、现场光线和可用镜头，拍后索取原图及预期裁切比例。
- **编号步骤**　将减去杂物、观察光向、选择焦段、等待动作和筛片串成能在现场照做的编号流程。
- **验证检查**　缩小预览确认第一眼落在主体，再放大检查边缘干扰和过度锐化的光晕。
- **交付形态**　提供一张点评卡，逐处标出画面位置、视觉干扰、重拍机位和保留此片时的裁切办法。

### 抖音短视频拆解与选题仿写 · [douyin_video_teardown](../skills/douyin_video_teardown/SKILL.md) · 2/6

- **触发场景**　说明何时需要单条抖音视频的十一项模板，何时应改做跨账号的趋势分析。
- **输入清单**　在观看前确认原视频链接或文件、目标赛道和拟借鉴的受众，说明缺失互动数字如何标注。
- **编号步骤**　为通看视频、标台词时间、填写十一项卡片、提取模板和改写五个选题连续编号。
- **验证检查**　抽查开头与转折处的时间码，逐项点清十一栏，确认五个变体保留句式且替换了主题。

### 从查资料到定稿的六步写作 · [human_first_writing](../skills/human_first_writing/SKILL.md) · 2/6

- **触发场景**　分别举出根据资料起草长文、保留作者语气改旧稿两种请求，并说明只核查断言时的转交方式。
- **输入清单**　要求交代目标读者、待证明的主张、原始材料、作者样稿和不能声称的结论。
- **编号步骤**　按主编定题、调研建表、作者起草、编辑修改、核查员查证、归档员存证编号，写出每次交接物。
- **交付形态**　把定稿、事实与来源对照表、仍未核实的句子分开交付，附一处删掉空话的前后对照。

### 给爆款视频打分并重写分镜 · [viral_video_deconstruction](../skills/viral_video_deconstruction/SKILL.md) · 2/6

- **触发场景**　写明适用于解释某条视频为什么留住观众并重写开场，另列只需抖音选题模板时的入口。
- **输入清单**　要求提供可播放片源、想保留的核心事实和改写面向的平台，片段不全时记录可见时长。
- **编号步骤**　按记录前三秒、五轴打分、选最弱项、重建分镜、改写三个版本和导出字幕编号。
- **验证检查**　让每个分数对应一处时间码，逐版复核三个开场确实不同且数字、人物和因果关系一致。

### 给口播视频配中文字幕 · [chinese_subtitle_workflow](../skills/chinese_subtitle_workflow/SKILL.md) · 3/6

- **触发场景**　明确有口播定稿且要配中文字幕时使用，只有原始音频时先取得用户确认的转写稿。
- **输入清单**　列出最终旁白稿、对时音轨、专名与数字校对表，以及是否需要 SRT 文件。
- **编号步骤**　将按语义断句、标起止时间、排查重叠、朗读对稿、导出逐项编号，把每行十二字限制放在断句步骤。

### 成套图文封面与内页设计 · [cover_poster_design](../skills/cover_poster_design/SKILL.md) · 3/6

- **触发场景**　分别举出只需单张海报与需要封面加成套图文的请求，前者在封面确认后结束。
- **编号步骤**　给一句话简报、逐页大纲、封面确认、批量内页、整套校对编号，标明封面文字有错时回到哪一步。
- **交付形态**　给出封面和内容页的文件命名示例，附页序、对应文案、字体与配色的交接清单。

### 逐条核查网传说法 · [fact_check_bs](../skills/fact_check_bs/SKILL.md) · 3/6

- **触发场景**　用网传数字和带引号的发言说明可核查范围，另举一条预测或玩笑解释为何不计分。
- **输入清单**　列出原始链接或全文、发言日期、视频时间码及用户最关心的断言，缺原文时索取准确引语。
- **编号步骤**　按拆分主张、追溯一手证据、逐条判定、计算整体分、提供可替换表述编号。

### 查找、筛选与安装 Agent 技能 · [find_skills](../skills/find_skills/SKILL.md) · 3/6

- **输入清单**　把领域、具体任务、目标 Agent、已装技能及能否使用外部工具集中成检索前清单。
- **编号步骤**　依次编号本地盘点、候选检索、阅读源码、对比选项、确认安装和路径回读，保留用户选择节点。
- **交付形态**　把分散的候选信息合为对比表，列来源、安装量、权限与已审阅文件，另附选中项的安装位置和限制。

### 用 Grok 查找 X 上的原帖和反应 · [grok_x_search](../skills/grok_x_search/SKILL.md) · 3/6

- **触发场景**　说明仅在需要 X 原帖或特定时段反应时启动，普通跨平台调研可用 last30days_research。
- **输入清单**　收集关键词、日期范围、目标账号和语言，只询问本机登录状态，不收集口令或令牌。
- **编号步骤**　给检查 Grok 客户端、设备授权、限时段只读检索、打开原帖和标注证据编号，把空结果扩词放在检索步骤。

## 完整度排名（73 个技能）

按得分降序，同分按英文名倒序，末十项即上方改进清单。

| 序号 | 技能 | 英文名 | 分数 | 字符 | 触发场景 | 输入清单 | 编号步骤 | 验证检查 | 交付形态 | 红线 |
|---:|---|---|---:|---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 1 | 论文问卷设计与小样本预测试 | [survey_questionnaire_pretest](../skills/survey_questionnaire_pretest/SKILL.md) | 6/6 | 4702 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 2 | 问卷数据清洗、信效度与回归分析 | [survey_data_analysis](../skills/survey_data_analysis/SKILL.md) | 6/6 | 7254 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 3 | 按课件和样卷整理期末考点 | [source_bound_exam_review](../skills/source_bound_exam_review/SKILL.md) | 6/6 | 4406 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 4 | 摄影比赛选片与投稿核对 | [photo_contest_submission](../skills/photo_contest_submission/SKILL.md) | 6/6 | 3636 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 5 | 电脑过热降频与风扇调校 | [pc_thermal_tuning](../skills/pc_thermal_tuning/SKILL.md) | 6/6 | 1649 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 6 | 远程操作电脑前检查权限与连接 | [paired_pc_task_preflight](../skills/paired_pc_task_preflight/SKILL.md) | 6/6 | 6761 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 7 | 规划游戏键位并排除冲突 | [key_binding_design](../skills/key_binding_design/SKILL.md) | 6/6 | 1582 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 8 | 显卡驱动更新与回滚决策 | [gpu_driver_update_rollback](../skills/gpu_driver_update_rollback/SKILL.md) | 6/6 | 6012 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 9 | 排查着色器卡顿与显存爆满 | [game_shader_cache_tuning](../skills/game_shader_cache_tuning/SKILL.md) | 6/6 | 4562 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 10 | 游戏存档备份、迁移与恢复 | [game_save_backup](../skills/game_save_backup/SKILL.md) | 6/6 | 1772 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 11 | 低掉帧游戏录屏与精彩片段剪辑 | [game_recording_workflow](../skills/game_recording_workflow/SKILL.md) | 6/6 | 3978 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 12 | 游戏性能基准测试与帧时间对比 | [game_performance_benchmarking](../skills/game_performance_benchmarking/SKILL.md) | 6/6 | 4397 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 13 | 游戏联机延迟与丢包排查 | [game_network_latency_triage](../skills/game_network_latency_triage/SKILL.md) | 6/6 | 5732 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 14 | 从日志定位游戏模组闪退 | [game_mod_troubleshooting](../skills/game_mod_troubleshooting/SKILL.md) | 6/6 | 2462 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 15 | 游戏启动器分支对比与隔离试用 | [game_launcher_fork_trial](../skills/game_launcher_fork_trial/SKILL.md) | 6/6 | 5413 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 16 | 英语口语定级与情景陪练 | [english_speaking_practice](../skills/english_speaking_practice/SKILL.md) | 6/6 | 3991 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 17 | 多段 AI 视频角色与剧情衔接 | [ai_video_series_continuity](../skills/ai_video_series_continuity/SKILL.md) | 6/6 | 4131 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 18 | AI 会员续费与重复订阅盘点 | [ai_subscription_audit](../skills/ai_subscription_audit/SKILL.md) | 6/6 | 1654 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 19 | AI 模型权益核查 | [ai_model_entitlement_check](../skills/ai_model_entitlement_check/SKILL.md) | 6/6 | 6550 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 20 | 排查陌生登录和应用授权通知 | [account_security_notice_triage](../skills/account_security_notice_triage/SKILL.md) | 6/6 | 4048 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 21 | 按预算出装机清单并核对兼容性 | [pc_build_config](../skills/pc_build_config/SKILL.md) | 5/6 | 2393 | ✓ | ✓ | ✓ | ✓ | — | ✓ |
| 22 | 开放世界游戏画质与帧率调优 | [open_world_graphics_tuning](../skills/open_world_graphics_tuning/SKILL.md) | 5/6 | 2190 | ✓ | ✓ | ✓ | ✓ | ✓ | — |
| 23 | 核实免费 API 签到额度能否使用 | [free_api_credit_checkin](../skills/free_api_credit_checkin/SKILL.md) | 5/6 | 5541 | ✓ | — | ✓ | ✓ | ✓ | ✓ |
| 24 | 制作可编辑的汇报与答辩 PPT | [dashi_ppt](../skills/dashi_ppt/SKILL.md) | 5/6 | 6870 | ✓ | ✓ | — | ✓ | ✓ | ✓ |
| 25 | 短视频开场与口播脚本 | [video_script_hooks](../skills/video_script_hooks/SKILL.md) | 4/6 | 3842 | — | ✓ | — | ✓ | ✓ | ✓ |
| 26 | 按模型写 AI 视频运镜提示词 | [video_prompt](../skills/video_prompt/SKILL.md) | 4/6 | 11785 | — | — | ✓ | ✓ | ✓ | ✓ |
| 27 | 为视频写配乐需求单 | [video_music_brief](../skills/video_music_brief/SKILL.md) | 4/6 | 2408 | — | ✓ | — | ✓ | ✓ | ✓ |
| 28 | 交付前核对脚本、配置与按键映射 | [validate_user_run_config](../skills/validate_user_run_config/SKILL.md) | 4/6 | 5278 | ✓ | ✓ | — | ✓ | — | ✓ |
| 29 | 旅行路线与当地美食攻略 | [travel_food_planning](../skills/travel_food_planning/SKILL.md) | 4/6 | 2324 | — | ✓ | — | ✓ | ✓ | ✓ |
| 30 | 按岗位改简历与模拟面试 | [resume_interview](../skills/resume_interview/SKILL.md) | 4/6 | 4735 | — | ✓ | — | ✓ | ✓ | ✓ |
| 31 | 用微习惯和思维记录应对拖延与情绪 | [psychology_habits](../skills/psychology_habits/SKILL.md) | 4/6 | 2485 | ✓ | ✓ | — | ✓ | — | ✓ |
| 32 | 从零起号与个人定位访谈 | [personal_brand](../skills/personal_brand/SKILL.md) | 4/6 | 3276 | — | — | ✓ | ✓ | ✓ | ✓ |
| 33 | 知识型直播带货话术与排期 | [livestream_sales_kol](../skills/livestream_sales_kol/SKILL.md) | 4/6 | 3033 | — | ✓ | — | ✓ | ✓ | ✓ |
| 34 | 近三十天跨平台专题调研 | [last30days_research](../skills/last30days_research/SKILL.md) | 4/6 | 3368 | — | ✓ | — | ✓ | ✓ | ✓ |
| 35 | 把每日热点变成视频选题 | [hot_topic_briefing](../skills/hot_topic_briefing/SKILL.md) | 4/6 | 2704 | — | ✓ | — | ✓ | ✓ | ✓ |
| 36 | 全屋收纳规划与装修验收 | [home_organization](../skills/home_organization/SKILL.md) | 4/6 | 5321 | — | ✓ | — | ✓ | ✓ | ✓ |
| 37 | 用照片规划数字人口播 | [digital_human_video](../skills/digital_human_video/SKILL.md) | 4/6 | 2733 | — | ✓ | — | ✓ | ✓ | ✓ |
| 38 | 方案辩论与双盲审稿 | [debate_dual_review](../skills/debate_dual_review/SKILL.md) | 4/6 | 2607 | ✓ | — | — | ✓ | ✓ | ✓ |
| 39 | 按读者问题选图并校对数据 | [data_visualization](../skills/data_visualization/SKILL.md) | 4/6 | 2299 | ✓ | ✓ | — | ✓ | — | ✓ |
| 40 | 把书、课程和播客变成练习卡 | [content_distill](../skills/content_distill/SKILL.md) | 4/6 | 3513 | — | ✓ | — | ✓ | ✓ | ✓ |
| 41 | 用 Concat 剪竖屏短片 | [concat_video_editing](../skills/concat_video_editing/SKILL.md) | 4/6 | 3010 | — | ✓ | — | ✓ | ✓ | ✓ |
| 42 | A 股公司财报与估值研究 | [ashare_research](../skills/ashare_research/SKILL.md) | 4/6 | 2186 | — | ✓ | — | ✓ | ✓ | ✓ |
| 43 | 小红书选题、笔记与评论运营 | [xiaohongshu_ops](../skills/xiaohongshu_ops/SKILL.md) | 3/6 | 3552 | — | — | — | ✓ | ✓ | ✓ |
| 44 | 从公开网页整理结构化数据 | [web_scraping_scrapling](../skills/web_scraping_scrapling/SKILL.md) | 3/6 | 3007 | — | — | — | ✓ | ✓ | ✓ |
| 45 | 把旁白稿拆成逐镜分镜表 | [voiceover_storyboard](../skills/voiceover_storyboard/SKILL.md) | 3/6 | 2754 | — | — | — | ✓ | ✓ | ✓ |
| 46 | 短视频标题封面与涨粉复盘 | [video_packaging_growth](../skills/video_packaging_growth/SKILL.md) | 3/6 | 3359 | — | — | — | ✓ | ✓ | ✓ |
| 47 | 中英论文、文档与字幕翻译 | [translation_workflow](../skills/translation_workflow/SKILL.md) | 3/6 | 4030 | — | — | — | ✓ | ✓ | ✓ |
| 48 | 社媒发帖前核对账号与定稿 | [social_publishing_browser_preflight](../skills/social_publishing_browser_preflight/SKILL.md) | 3/6 | 1658 | ✓ | — | — | ✓ | — | ✓ |
| 49 | 从社媒爆帖和评论找用户需求 | [social_media_research](../skills/social_media_research/SKILL.md) | 3/6 | 3569 | — | — | — | ✓ | ✓ | ✓ |
| 50 | 把常用工作流写成 Agent 技能 | [skill_creator](../skills/skill_creator/SKILL.md) | 3/6 | 3466 | — | ✓ | — | ✓ | — | ✓ |
| 51 | 追踪海外短视频流行趋势 | [short_form_trend_research](../skills/short_form_trend_research/SKILL.md) | 3/6 | 2225 | — | — | — | ✓ | ✓ | ✓ |
| 52 | 用 Python 批量处理办公文件 | [python_office_automation](../skills/python_office_automation/SKILL.md) | 3/6 | 3730 | — | ✓ | — | ✓ | — | ✓ |
| 53 | 演讲稿组织与计时彩排 | [public_speaking](../skills/public_speaking/SKILL.md) | 3/6 | 2701 | ✓ | — | — | ✓ | — | ✓ |
| 54 | 用示例和失败案例改进提示词 | [prompt_engineering](../skills/prompt_engineering/SKILL.md) | 3/6 | 2918 | — | ✓ | — | ✓ | — | ✓ |
| 55 | 基金与股票持仓提醒清单 | [price_alert_monitoring](../skills/price_alert_monitoring/SKILL.md) | 3/6 | 2105 | — | — | — | ✓ | ✓ | ✓ |
| 56 | 从公开作品提炼人物思维方法 | [nuwa_thinking_distill](../skills/nuwa_thinking_distill/SKILL.md) | 3/6 | 2818 | — | ✓ | — | ✓ | — | ✓ |
| 57 | 用 Muse 办理日常琐事 | [muse_life_skills_cn](../skills/muse_life_skills_cn/SKILL.md) | 3/6 | 3615 | — | ✓ | — | ✓ | — | ✓ |
| 58 | 每月记账与净资产复盘 | [monthly_money_review](../skills/monthly_money_review/SKILL.md) | 3/6 | 2510 | — | — | — | ✓ | ✓ | ✓ |
| 59 | 用间隔复习和主动回忆备考 | [memory_retrieval_learning](../skills/memory_retrieval_learning/SKILL.md) | 3/6 | 2383 | — | ✓ | — | ✓ | — | ✓ |
| 60 | 给智能体循环设置停止条件 | [loop_engineering](../skills/loop_engineering/SKILL.md) | 3/6 | 2781 | ✓ | — | — | ✓ | — | ✓ |
| 61 | 日常纠纷事实整理与合同初查 | [legal_basics](../skills/legal_basics/SKILL.md) | 3/6 | 2731 | — | — | — | ✓ | ✓ | ✓ |
| 62 | 按人数和忌口安排一周家常菜 | [home_cooking](../skills/home_cooking/SKILL.md) | 3/6 | 4432 | — | ✓ | — | ✓ | — | ✓ |
| 63 | 用睡眠和心率数据安排下一周 | [health_data_review](../skills/health_data_review/SKILL.md) | 3/6 | 2547 | — | — | — | ✓ | ✓ | ✓ |
| 64 | 用 Grok 查找 X 上的原帖和反应 | [grok_x_search](../skills/grok_x_search/SKILL.md) | 3/6 | 2724 | — | — | — | ✓ | ✓ | ✓ |
| 65 | 查找、筛选与安装 Agent 技能 | [find_skills](../skills/find_skills/SKILL.md) | 3/6 | 3477 | ✓ | — | — | ✓ | — | ✓ |
| 66 | 逐条核查网传说法 | [fact_check_bs](../skills/fact_check_bs/SKILL.md) | 3/6 | 2824 | — | — | — | ✓ | ✓ | ✓ |
| 67 | 成套图文封面与内页设计 | [cover_poster_design](../skills/cover_poster_design/SKILL.md) | 3/6 | 2289 | — | ✓ | — | ✓ | — | ✓ |
| 68 | 给口播视频配中文字幕 | [chinese_subtitle_workflow](../skills/chinese_subtitle_workflow/SKILL.md) | 3/6 | 1858 | — | — | — | ✓ | ✓ | ✓ |
| 69 | 给爆款视频打分并重写分镜 | [viral_video_deconstruction](../skills/viral_video_deconstruction/SKILL.md) | 2/6 | 2316 | — | — | — | — | ✓ | ✓ |
| 70 | 从查资料到定稿的六步写作 | [human_first_writing](../skills/human_first_writing/SKILL.md) | 2/6 | 2509 | — | — | — | ✓ | — | ✓ |
| 71 | 抖音短视频拆解与选题仿写 | [douyin_video_teardown](../skills/douyin_video_teardown/SKILL.md) | 2/6 | 2283 | — | — | — | — | ✓ | ✓ |
| 72 | 旅行与街拍构图、用光和选片 | [photography_composition](../skills/photography_composition/SKILL.md) | 1/6 | 3387 | — | — | — | — | — | ✓ |
| 73 | 从收支到应急金的个人理财规划 | [personal_finance_planning](../skills/personal_finance_planning/SKILL.md) | 1/6 | 3263 | — | — | — | — | — | ✓ |
