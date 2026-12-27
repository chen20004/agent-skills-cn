# Agent Skills CN

[![Validate skills](https://github.com/chen20004/agent-skills-cn/actions/workflows/validate.yml/badge.svg)](https://github.com/chen20004/agent-skills-cn/actions/workflows/validate.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE) [English](README.en.md)

一套面向中文用户的 AI Agent 技能（Skills）合集，共 68 个技能，覆盖短视频创作、研究写作、理财、健康、旅行、办公自动化与开发者工作流。

每个技能是一个自包含目录：`SKILL.md` 写清触发场景、输入、工作流、检查清单与交付标准；`skill.yaml` 提供名称、标题、简介与分类，方便 Agent 框架索引和加载。技能以可移植的 Markdown 工作流为主，不绑定单一模型，可适配 Muse、Codex、Claude Code 等支持 Skills 的 Agent 环境（涉及平台专有工具的步骤需按目标环境替换）。

## 快速开始

```bash
git clone https://github.com/chen20004/agent-skills-cn.git
cd agent-skills-cn
python3 tools/validate_skills.py   # 校验全部技能结构
```

用自带工具浏览、搜索和安装技能：

```bash
python3 tools/skillctl.py list
python3 tools/skillctl.py search video
python3 tools/skillctl.py install pc_build_config --to ~/.agent/skills
```

也可以直接复制技能目录。更多见 [快速开始](docs/getting-started.md)、[技能编写指南](docs/authoring-a-skill.md)、[FAQ](docs/faq.md) 与 [示例](examples/README.md)；机器可读的技能索引在 [catalog.json](catalog.json)。

## 技能目录

### Business

| 技能 | 说明 |
|---|---|
| [Social Publishing Browser Preflight](skills/social_publishing_browser_preflight/SKILL.md) | Verify the signed-in account and preserve the exact approved post before a browser publish, so an expired login stops the run early instead of failing mid-publish. |

### Health and fitness

| 技能 | 说明 |
|---|---|
| [Health Data Review](skills/health_data_review/SKILL.md) | Take a daily health snapshot from Apple Health or Health Connect, read it against a baseline, and plan the next week. |
| [Home Cooking](skills/home_cooking/SKILL.md) | Cook Chinese home dishes from a technique first method, with per serving recipes, kitchen setup, weekly planning and general nutrition knowledge. |
| [Psychology Habits and Emotions](skills/psychology_habits/SKILL.md) | Build habits with the Four Laws of Behavior Change and work through difficult emotions with structured CBT thought records, as self help only, never as diagnosis or therapy. |

### Travel and local plans

| 技能 | 说明 |
|---|---|
| [Travel and Food Planning](skills/travel_food_planning/SKILL.md) | Plan a trip with a day by day itinerary, a local food guide, safety notes and a budget, researched across five areas in parallel. |

### Work and knowledge

| 技能 | 说明 |
|---|---|
| [Account Security Notice Triage](skills/account_security_notice_triage/SKILL.md) | Triage an unknown app, login or authorization in an account security notice: identify what it is, cross-check recent signups, then give proportionate revoke and recovery steps. |
| [AI Subscription Audit](skills/ai_subscription_audit/SKILL.md) | Audit overlapping AI subscriptions: map what each plan actually covers, find duplicate capability, and decide keep, downgrade or cancel with renewal dates. |
| [AI Video Series Continuity](skills/ai_video_series_continuity/SKILL.md) | Keep one locked character and story state across independently generated AI video segments, with a frame check of every segment before stitching or delivery. |
| [A-Share Research](skills/ashare_research/SKILL.md) | Research a listed A-share company through financials, valuation history, news and screening, for study only. |
| [Chinese Subtitle Workflow](skills/chinese_subtitle_workflow/SKILL.md) | Produce accurate Chinese subtitles for a short video from its narration script, with timing and proofing checks. |
| [Concat Video Editing](skills/concat_video_editing/SKILL.md) | Plan and produce short vertical videos with Concat, the free open source video editor, and hand the user a ready edit spec plus a finished clip. |
| [Content Distill](skills/content_distill/SKILL.md) | Distill a book, long video, podcast or course into a set of executable skills with verified capability cards, not summaries. |
| [Cover and Poster Design](skills/cover_poster_design/SKILL.md) | Turn one sentence into an outline, a cover and a batch of matching content pages for an image text post, with style held across the set. |
| [Dashi PPT](skills/dashi_ppt/SKILL.md) | Build polished presentation decks in 12 visual themes, editable in the browser and exportable as HTML, PDF or real editable PPTX. |
| [Data Visualization](skills/data_visualization/SKILL.md) | Turn data into the simplest chart that answers the reader question, with one palette, one scale and verified numbers. |
| [Debate and Dual Blind Review](skills/debate_dual_review/SKILL.md) | Settle a choice with two blind subagent sides that argue and cross check each other, then decide on verified evidence. |
| [Digital Human Talking Head Video](skills/digital_human_video/SKILL.md) | Plan a lip synced digital human video from one photo and one script, with a cost gate, segment checks and a packaging spec. |
| [Douyin Video Teardown](skills/douyin_video_teardown/SKILL.md) | Turn one Douyin video into an 11 field teardown card with a reusable template and five topic variations. |
| [English Speaking Practice](skills/english_speaking_practice/SKILL.md) | Run leveled English speaking practice for Chinese learners: place the learner on a TOEIC or IELTS band, roleplay real scenes, correct sentence by sentence, and recycle errors until they stick. |
| [Game Save Backup and Migration](skills/game_save_backup/SKILL.md) | Back up, move and restore PC game saves safely: find every save location, copy with checksums, resolve cloud conflicts and verify in game. |
| [Game Mod Troubleshooting](skills/game_mod_troubleshooting/SKILL.md) | Diagnose modded PC game crashes, shader stalls and broken key bindings from logs and configs, fixing one variable at a time with backups. |
| [Game Recording and Short Clip Workflow](skills/game_recording_workflow/SKILL.md) | Record PC gameplay without tanking FPS: pick encoder and bitrate by GPU, separate audio tracks, use a replay buffer, and cut vertical short clips with checks. |
| [Game Shader Cache and VRAM Tuning](skills/game_shader_cache_tuning/SKILL.md) | Fix PC game shader-compilation stutter and VRAM pressure: measure frame times first, rebuild caches cleanly after driver or game updates, and budget texture and ray-tracing settings against real VRAM. |
| [Game Launcher Fork Trial](skills/game_launcher_fork_trial/SKILL.md) | Evaluate a community fork or new launcher build without risking a working install: verify provenance and hashes, trial in a separate folder, back up saves, and keep a tested rollback. |
| [Fact Check a Claim](skills/fact_check_bs/SKILL.md) | Check a viral video, article or post claim by claim against sources, give each claim a verdict, and score the whole piece. |
| [Find Skills](skills/find_skills/SKILL.md) | Discover and install agent skills for any task, by searching skills.sh and GitHub, verifying quality, and adapting the chosen skill to Muse. |
| [Free API Credit Check-In](skills/free_api_credit_checkin/SKILL.md) | Register free daily check-in API credit sites, prove the credits actually spend in a supported client, and report balances with a spend-first order. |
| [Grok X Search](skills/grok_x_search/SKILL.md) | Search public posts on X through Grok Build for reactions, quotes and hot discussions, read only, with a Grok subscription. |
| [Home Organization](skills/home_organization/SKILL.md) | Plan whole home storage, run a renovation stage by stage, check quotes and contracts, and keep the home tidy after moving in. |
| [Hot Topic Daily Briefing](skills/hot_topic_briefing/SKILL.md) | Run a daily hot topic briefing with event grouping and double scoring, and turn the top events into short video ideas. |
| [Human First Writing](skills/human_first_writing/SKILL.md) | Write with a six role workflow that researches, drafts, edits and fact checks in order, in a concrete human voice. |
| [Last 30 Days Research](skills/last30days_research/SKILL.md) | Research any topic across the last 30 days from many social and news sources, scored by real engagement, and synthesized into a cited brief. |
| [Key Binding Design](skills/key_binding_design/SKILL.md) | Design conflict-free PC game key bindings: map every action, scan for duplicate keys across contexts, and verify in game before delivery. |
| [Legal Basics](skills/legal_basics/SKILL.md) | Sort out everyday legal questions into structured facts, check contract clauses against a checklist, and lay out rights protection steps as general education, never as specific legal advice. |
| [Knowledge Style Livestream Selling](skills/livestream_sales_kol/SKILL.md) | Write knowledge style livestream sales copy in the Dong Yuhui method, with a story score, a five step script and a minute by minute stream plan. |
| [Loop Engineering](skills/loop_engineering/SKILL.md) | Design guardrailed agentic loops from five patterns, with stop conditions, caps and a separate evaluator, built on cron jobs and subagents. |
| [Memory Retrieval and Learning](skills/memory_retrieval_learning/SKILL.md) | Build evidence based learning plans with spaced repetition, retrieval practice and interleaving, and track retention until it sticks. |
| [Monthly Money Review](skills/monthly_money_review/SKILL.md) | Take a monthly snapshot of balances and net worth, categorise spending, check fund goal progress and flag allocation drift without trading. |
| [Muse Life Skills in Chinese](skills/muse_life_skills_cn/SKILL.md) | Solve everyday Chinese life tasks in three steps, from price protection and ticket standby to bill sorting and photo search, using Muse tools directly. |
| [Nuwa Thinking Distill](skills/nuwa_thinking_distill/SKILL.md) | Distill a real person's thinking from their public works into five layers, then use that lens to analyze a decision or explain a topic. |
| [Open World Graphics Tuning](skills/open_world_graphics_tuning/SKILL.md) | Tune an open-world PC game for stable FPS at the player's resolution, budgeting VRAM and testing one setting group at a time on a repeatable route. |
| [Paired PC Task Preflight](skills/paired_pc_task_preflight/SKILL.md) | Before promising a task on the user's paired PC, prove the exact control, capture or local-hardware primitive, state its ceiling up front, and diagnose a dropped connection by layer. |
| [PC Build Config](skills/pc_build_config/SKILL.md) | Build a complete PC parts list from a budget and purpose, with compatibility checks and prices verified against current sources. |
| [PC Thermal Tuning](skills/pc_thermal_tuning/SKILL.md) | Diagnose and fix PC overheating and thermal throttling: measure first, then fan curves, undervolting and airflow, verifying with a repeatable load. |
| [Personal Brand Launch](skills/personal_brand/SKILL.md) | Launch a personal IP account from zero with a seven stage interview that pins down a unique niche, one platform, reference accounts, a first milestone and a commitment mechanism, then saves it as a launch profile. |
| [Personal Finance Planning](skills/personal_finance_planning/SKILL.md) | Plan personal finances with a five pillar framework for cash flow, net worth, debt, emergency fund and investing, adapted to China, for education only. |
| [Photo Contest Submission](skills/photo_contest_submission/SKILL.md) | Find photo contests the photographer can realistically enter, verify eligibility from the original files, fill entry caps and categories, and submit with a read-back of each entry. |
| [Photography Composition](skills/photography_composition/SKILL.md) | Plan a shot, critique a photo and direct edits with first principles composition, light, lens and curation rules for portrait, travel, street and food photography. |
| [Price and Holdings Monitoring](skills/price_alert_monitoring/SKILL.md) | Watch a list of holdings and funds with alert rules and morning and evening digests. |
| [Prompt Engineering](skills/prompt_engineering/SKILL.md) | Write better prompts with few shot examples, step by step reasoning, layered structure, testing and failure handling. |
| [Public Speaking](skills/public_speaking/SKILL.md) | Build, improve, prepare or rehearse a talk around one thread with three arguments, planned attention hooks and a strong close. |
| [Python Office Automation](skills/python_office_automation/SKILL.md) | Automate Excel, Word and PDF office work with small reviewed Python scripts, checked formulas and safe saves on shared files. |
| [Resume and Interview](skills/resume_interview/SKILL.md) | Write an ATS friendly resume with result based bullets and prepare coding, system design, behavioral and salary interviews step by step. |
| [Short-Form Trend Research](skills/short_form_trend_research/SKILL.md) | Find what is trending on TikTok, Shorts and Reels, explain why a video went viral, and turn trends into hooks and video ideas. |
| [Skill Creator](skills/skill_creator/SKILL.md) | Create a new Muse skill from scratch, improve an existing one, and test it with test prompts and evaluation before saving it. |
| [Social Media Research](skills/social_media_research/SKILL.md) | Find outlier posts, mine comments, tear down competitors and discover trends on public social platforms, and turn the findings into a usable playbook. |
| [Source-Bound Exam Review](skills/source_bound_exam_review/SKILL.md) | Build exam review material from the user's own slides, textbook edition or sample paper, with provenance marked per item so supplemented content is never presented as a confirmed exam point. |
| [Survey Questionnaire Design and Pretest](skills/survey_questionnaire_pretest/SKILL.md) | Design and pretest a research questionnaire: map items to constructs, catch leading and double-barrelled wording, pilot with real respondents, and fix flaws before formal collection. |
| [Translation Workflow](skills/translation_workflow/SKILL.md) | Translate between Chinese and English with locked terminology, a translationese check and timing-safe subtitle translation for academic, document and subtitle work. |
| [Validate User Run Config](skills/validate_user_run_config/SKILL.md) | Validate a config, key binding or script file before the user runs it on their own machine, so duplicate bindings, native and mod key collisions and unverified mappings are caught before delivery. |
| [Video Background Music Brief](skills/video_music_brief/SKILL.md) | Turn a video topic into a scene first music brief with tempo, form and mix notes, so the soundtrack fits the voiceover instead of fighting it. |
| [Video Packaging and Growth](skills/video_packaging_growth/SKILL.md) | Package a video title and thumbnail as one unit, triage comments, plan the week, rank niche outliers and read retention to find one fix. |
| [Video Prompt](skills/video_prompt/SKILL.md) | Write a tight, model-aware motion prompt for AI video generation (Veo 3.1, Sora 2, Kling 3.0, Runway Gen-4, Luma, Pika, Hailuo, Wan, Seedance) for text-to-video, image-to-video, video-to-video, extend and multi-shot, with beat structure, camera vocabulary and audio blocks. Prompt-only by default; it does not generate the video itself. |
| [Video Script Hooks](skills/video_script_hooks/SKILL.md) | Write a short video script from a raw idea with five hooks off 21 formulas, scored, then the full spoken script with retention beats marked. |
| [Viral Video Deconstruction](skills/viral_video_deconstruction/SKILL.md) | Deconstruct a short video into a hook diagnosis, five axis score, storyboard and rewrite scripts. |
| [Voiceover Video Storyboard](skills/voiceover_storyboard/SKILL.md) | Turn a narration script into a shot by shot storyboard with motion direction and timed subtitles, ready to render in an editor. |
| [Web Scraping with Scrapling](skills/web_scraping_scrapling/SKILL.md) | Collect structured public web data for price checks, market research and trend tracking, using Muse tools first and Scrapling only as a reviewed script. |
| [Xiaohongshu Operations](skills/xiaohongshu_ops/SKILL.md) | Analyse the Xiaohongshu home feed and an account, generate publishable topic ideas, replicate viral notes and run comment replies in the account voice. |

## 快速演示

```bash
$ python3 tools/skillctl.py categories
Business                                 1
Health and fitness                       3
Travel and local plans                   1
Work and knowledge                       60

$ python3 tools/skillctl.py search game
game_mod_troubleshooting   Diagnose modded PC game crashes...
game_save_backup           Back up, move and restore PC game saves...
open_world_graphics_tuning Tune an open-world PC game for stable FPS...
game_recording_workflow    Record PC gameplay without tanking FPS...

$ python3 tools/validate_skills.py
OK: 66 skills validated
```

## 结构与兼容性

```mermaid
flowchart LR
    A[skills/*/SKILL.md<br/>工作流] --> C[catalog.json<br/>机器可读索引]
    B[skills/*/skill.yaml<br/>索引卡] --> C
    C --> D[tools/skillctl.py<br/>浏览 / 搜索 / 安装]
    A --> E[tools/validate_skills.py<br/>结构校验 + CI]
    B --> E
```

| 环境 | 用法 |
|---|---|
| Muse | 把技能目录放入自定义技能目录，`skill.yaml` 供索引加载 |
| Codex | 仓库根目录的 `AGENTS.md` 给出维护规范；技能正文可直接作为任务说明引用 |
| Claude Code | 把 `SKILL.md` 放入技能目录，平台专有工具步骤按等价工具替换 |
| 其他 Agent 框架 | 读取 `catalog.json` 路由到技能，再执行 `SKILL.md` 工作流 |

## 维护方式

- 每个技能改动都应通过 `tools/validate_skills.py` 校验，CI 会在每次 push / PR 时自动运行校验与单元测试。
- 新增技能请同时提交 `SKILL.md` 与 `skill.yaml`，并在 README 目录中登记，见 [CONTRIBUTING.md](CONTRIBUTING.md)。
- 部分技能的方法源自公开的开源项目，来源链接保留在各自 `SKILL.md` 中，汇总见 [ATTRIBUTION.md](ATTRIBUTION.md)。

## 许可

本仓库的原创内容以 [MIT License](LICENSE) 发布。被引用的上游项目及其商标、方法与素材归各自作者所有，见 [ATTRIBUTION.md](ATTRIBUTION.md)。
