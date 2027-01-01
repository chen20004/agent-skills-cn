# Agent Skills CN

[中文](README.md) · [Quick start](docs/getting-started.md) · [Quality report](docs/quality-report.md) · [License](LICENSE)

An offline platform with <!-- BEGIN GENERATED SKILL COUNT -->73<!-- END GENERATED SKILL COUNT --> portable agent workflows for Chinese-speaking users. Each directory contains a Markdown workflow and a bilingual metadata card.

## What's new in 2.0

- Search in Chinese, English or both. BM25F covers the entire workflow and supports category and tag filters.
- Describe a goal to get a ranked plan with matched terms, prerequisites in execution order and an estimated total duration.
- Install an ordered profile for short videos, thesis work, exams, personal finance, games or English practice. Check local changes, back up updates and roll back.
- Open [the Chinese site](docs/index.html) directly from disk. Press `/` to search, explore related skills and copy install commands. No server or external assets are needed.
- Export selected workflows for Codex, Claude Code or Cursor with a conversion note.

## Quick start

Use Python 3.10+ from the project root. No packages are required. On Windows, `py -3` can replace `python3`.

```bash
python3 tools/skillctl.py search "游戏 VRAM" --limit 5
python3 tools/skillctl.py recommend "我想做抖音短视频涨粉"
python3 tools/skillctl.py install pc_build_config --to ~/.agent/skills
python3 tools/skillctl.py profile install short-video --to ~/.agent/skills
python3 tools/skillctl.py status --to ~/.agent/skills
python3 tools/skillctl.py export video_script_hooks --format all --to ./exports
```

Discovery and package operations are local. Some individual workflows call external tools. Map those steps to the permissions and capabilities of your agent. See [FAQ](docs/faq.md), [the authoring guide](docs/authoring-a-skill.md) and [upstream credits](ATTRIBUTION.md).

## Skill index

<!-- BEGIN GENERATED SKILL INDEX -->

### Video production (8)

| Skill | Description |
|---|---|
| [AI Video Series Continuity](skills/ai_video_series_continuity/SKILL.md) | Keep one locked character and story state across independently generated AI video segments, with a frame check of every segment before stitching or delivery. |
| [Chinese Subtitle Workflow](skills/chinese_subtitle_workflow/SKILL.md) | Produce accurate Chinese subtitles for a short video from its narration script, with timing and proofing checks. |
| [Concat Video Editing](skills/concat_video_editing/SKILL.md) | Plan and produce short vertical videos with Concat, the free open source video editor, and hand the user a ready edit spec plus a finished clip. |
| [Digital Human Talking Head Video](skills/digital_human_video/SKILL.md) | Plan a lip synced digital human video from one photo and one script, with a cost gate, segment checks and a packaging spec. |
| [Video Background Music Brief](skills/video_music_brief/SKILL.md) | Turn a video topic into a scene first music brief with tempo, form and mix notes, so the soundtrack fits the voiceover instead of fighting it. |
| [Video Prompt](skills/video_prompt/SKILL.md) | Write a tight, model-aware motion prompt for AI video generation (Veo 3.1, Sora 2, Kling 3.0, Runway Gen-4, Luma, Pika, Hailuo, Wan, Seedance) for text-to-video, image-to-video, video-to-video, extend and multi-shot, with beat structure, camera vocabulary and audio blocks. Prompt-only by default; it does not generate the video itself. |
| [Video Script Hooks](skills/video_script_hooks/SKILL.md) | Write a short video script from a raw idea with five hooks off 21 formulas, scored, then the full spoken script with retention beats marked. |
| [Voiceover Video Storyboard](skills/voiceover_storyboard/SKILL.md) | Turn a narration script into a shot by shot storyboard with motion direction and timed subtitles, ready to render in an editor. |

### Social media and audience growth (10)

| Skill | Description |
|---|---|
| [Douyin Video Teardown](skills/douyin_video_teardown/SKILL.md) | Turn one Douyin video into an 11 field teardown card with a reusable template and five topic variations. |
| [Hot Topic Daily Briefing](skills/hot_topic_briefing/SKILL.md) | Run a daily hot topic briefing with event grouping and double scoring, and turn the top events into short video ideas. |
| [Knowledge Style Livestream Selling](skills/livestream_sales_kol/SKILL.md) | Write knowledge style livestream sales copy in the Dong Yuhui method, with a story score, a five step script and a minute by minute stream plan. |
| [Personal Brand Launch](skills/personal_brand/SKILL.md) | Launch a personal IP account from zero with a seven stage interview that pins down a unique niche, one platform, reference accounts, a first milestone and a commitment mechanism, then saves it as a launch profile. |
| [Short-Form Trend Research](skills/short_form_trend_research/SKILL.md) | Find what is trending on TikTok, Shorts and Reels, explain why a video went viral, and turn trends into hooks and video ideas. |
| [Social Media Research](skills/social_media_research/SKILL.md) | Find outlier posts, mine comments, tear down competitors and discover trends on public social platforms, and turn the findings into a usable playbook. |
| [Social Publishing Browser Preflight](skills/social_publishing_browser_preflight/SKILL.md) | Verify the signed-in account and preserve the exact approved post before a browser publish, so an expired login stops the run early instead of failing mid-publish. |
| [Video Packaging and Growth](skills/video_packaging_growth/SKILL.md) | Package a video title and thumbnail as one unit, triage comments, plan the week, rank niche outliers and read retention to find one fix. |
| [Viral Video Deconstruction](skills/viral_video_deconstruction/SKILL.md) | Deconstruct a short video into a hook diagnosis, five axis score, storyboard and rewrite scripts. |
| [Xiaohongshu Operations](skills/xiaohongshu_ops/SKILL.md) | Analyse the Xiaohongshu home feed and an account, generate publishable topic ideas, replicate viral notes and run comment replies in the account voice. |

### Research and writing (8)

| Skill | Description |
|---|---|
| [Debate and Dual Blind Review](skills/debate_dual_review/SKILL.md) | Settle a choice with two blind subagent sides that argue and cross check each other, then decide on verified evidence. |
| [Fact Check a Claim](skills/fact_check_bs/SKILL.md) | Check a viral video, article or post claim by claim against sources, give each claim a verdict, and score the whole piece. |
| [Grok X Search](skills/grok_x_search/SKILL.md) | Search public posts on X through Grok Build for reactions, quotes and hot discussions, read only, with a Grok subscription. |
| [Human First Writing](skills/human_first_writing/SKILL.md) | Write with a six role workflow that researches, drafts, edits and fact checks in order, in a concrete human voice. |
| [Last 30 Days Research](skills/last30days_research/SKILL.md) | Research any topic across the last 30 days from many social and news sources, scored by real engagement, and synthesized into a cited brief. |
| [Nuwa Thinking Distill](skills/nuwa_thinking_distill/SKILL.md) | Distill a real person's thinking from their public works into five layers, then use that lens to analyze a decision or explain a topic. |
| [Survey Data Analysis](skills/survey_data_analysis/SKILL.md) | Clean questionnaire responses against a codebook, check reliability and validity per dimension, then run group, correlation and regression analyses with assumptions and effect sizes reported. |
| [Survey Questionnaire Design and Pretest](skills/survey_questionnaire_pretest/SKILL.md) | Design and pretest a research questionnaire: map items to constructs, catch leading and double-barrelled wording, pilot with real respondents, and fix flaws before formal collection. |

### Learning and exams (5)

| Skill | Description |
|---|---|
| [Content Distill](skills/content_distill/SKILL.md) | Distill a book, long video, podcast or course into a set of executable skills with verified capability cards, not summaries. |
| [English Speaking Practice](skills/english_speaking_practice/SKILL.md) | Run leveled English speaking practice for Chinese learners: place the learner on a TOEIC or IELTS band, roleplay real scenes, correct sentence by sentence, and recycle errors until they stick. |
| [Memory Retrieval and Learning](skills/memory_retrieval_learning/SKILL.md) | Build evidence based learning plans with spaced repetition, retrieval practice and interleaving, and track retention until it sticks. |
| [Source-Bound Exam Review](skills/source_bound_exam_review/SKILL.md) | Build exam review material from the user's own slides, textbook edition or sample paper, with provenance marked per item so supplemented content is never presented as a confirmed exam point. |
| [Translation Workflow](skills/translation_workflow/SKILL.md) | Translate between Chinese and English with locked terminology, a translationese check and timing-safe subtitle translation for academic, document and subtitle work. |

### Personal finance and spending (5)

| Skill | Description |
|---|---|
| [AI Subscription Audit](skills/ai_subscription_audit/SKILL.md) | Audit overlapping AI subscriptions: map what each plan actually covers, find duplicate capability, and decide keep, downgrade or cancel with renewal dates. |
| [A-Share Research](skills/ashare_research/SKILL.md) | Research a listed A-share company through financials, valuation history, news and screening, for study only. |
| [Monthly Money Review](skills/monthly_money_review/SKILL.md) | Take a monthly snapshot of balances and net worth, categorise spending, check fund goal progress and flag allocation drift without trading. |
| [Personal Finance Planning](skills/personal_finance_planning/SKILL.md) | Plan personal finances with a five pillar framework for cash flow, net worth, debt, emergency fund and investing, adapted to China, for education only. |
| [Price and Holdings Monitoring](skills/price_alert_monitoring/SKILL.md) | Watch a list of holdings and funds with alert rules and morning and evening digests. |

### Health and daily life (6)

| Skill | Description |
|---|---|
| [Health Data Review](skills/health_data_review/SKILL.md) | Take a daily health snapshot from Apple Health or Health Connect, read it against a baseline, and plan the next week. |
| [Home Cooking](skills/home_cooking/SKILL.md) | Cook Chinese home dishes from a technique first method, with per serving recipes, kitchen setup, weekly planning and general nutrition knowledge. |
| [Home Organization](skills/home_organization/SKILL.md) | Plan whole home storage, run a renovation stage by stage, check quotes and contracts, and keep the home tidy after moving in. |
| [Legal Basics](skills/legal_basics/SKILL.md) | Sort out everyday legal questions into structured facts, check contract clauses against a checklist, and lay out rights protection steps as general education, never as specific legal advice. |
| [Muse Life Skills in Chinese](skills/muse_life_skills_cn/SKILL.md) | Solve everyday Chinese life tasks in three steps, from price protection and ticket standby to bill sorting and photo search, using Muse tools directly. |
| [Psychology Habits and Emotions](skills/psychology_habits/SKILL.md) | Build habits with the Four Laws of Behavior Change and work through difficult emotions with structured CBT thought records, as self help only, never as diagnosis or therapy. |

### Travel and photography (3)

| Skill | Description |
|---|---|
| [Photo Contest Submission](skills/photo_contest_submission/SKILL.md) | Find photo contests the photographer can realistically enter, verify eligibility from the original files, fill entry caps and categories, and submit with a read-back of each entry. |
| [Photography Composition](skills/photography_composition/SKILL.md) | Plan a shot, critique a photo and direct edits with first principles composition, light, lens and curation rules for portrait, travel, street and food photography. |
| [Travel and Food Planning](skills/travel_food_planning/SKILL.md) | Plan a trip with a day by day itinerary, a local food guide, safety notes and a budget, researched across five areas in parallel. |

### Gaming and hardware (12)

| Skill | Description |
|---|---|
| [Game Launcher Fork Trial](skills/game_launcher_fork_trial/SKILL.md) | Evaluate a community fork or new launcher build without risking a working install: verify provenance and hashes, trial in a separate folder, back up saves, and keep a tested rollback. |
| [Game Mod Troubleshooting](skills/game_mod_troubleshooting/SKILL.md) | Diagnose modded PC game crashes, shader stalls and broken key bindings from logs and configs, fixing one variable at a time with backups. |
| [Game Network Latency Triage](skills/game_network_latency_triage/SKILL.md) | Separate local Wi-Fi, ISP, server and frame-rate causes of online-game lag with timed ping, jitter and packet-loss measurements before changing any settings. |
| [Game Performance Benchmarking](skills/game_performance_benchmarking/SKILL.md) | Run a reproducible frame-time comparison between drivers, launchers, presets or hardware: fixed route, warm-up run, 1% lows and medians, so the verdict survives rerunning. |
| [Game Recording and Short Clip Workflow](skills/game_recording_workflow/SKILL.md) | Record PC gameplay without tanking FPS: pick encoder and bitrate by GPU, separate audio tracks, use a replay buffer, and cut vertical short clips with checks. |
| [Game Save Backup and Migration](skills/game_save_backup/SKILL.md) | Back up, move and restore PC game saves safely: find every save location, copy with checksums, resolve cloud conflicts and verify in game. |
| [Game Shader Cache and VRAM Tuning](skills/game_shader_cache_tuning/SKILL.md) | Fix PC game shader-compilation stutter and VRAM pressure: measure frame times first, rebuild caches cleanly after driver or game updates, and budget texture and ray-tracing settings against real VRAM. |
| [GPU Driver Update and Rollback](skills/gpu_driver_update_rollback/SKILL.md) | Decide whether a GPU driver update is worth it, record the working version first, install from the official source, verify with the same test scene, and roll back cleanly if it regresses. |
| [Key Binding Design](skills/key_binding_design/SKILL.md) | Design conflict-free PC game key bindings: map every action, scan for duplicate keys across contexts, and verify in game before delivery. |
| [Open World Graphics Tuning](skills/open_world_graphics_tuning/SKILL.md) | Tune an open-world PC game for stable FPS at the player's resolution, budgeting VRAM and testing one setting group at a time on a repeatable route. |
| [PC Build Config](skills/pc_build_config/SKILL.md) | Build a complete PC parts list from a budget and purpose, with compatibility checks and prices verified against current sources. |
| [PC Thermal Tuning](skills/pc_thermal_tuning/SKILL.md) | Diagnose and fix PC overheating and thermal throttling: measure first, then fan curves, undervolting and airflow, verifying with a repeatable load. |

### Office and careers (6)

| Skill | Description |
|---|---|
| [Cover and Poster Design](skills/cover_poster_design/SKILL.md) | Turn one sentence into an outline, a cover and a batch of matching content pages for an image text post, with style held across the set. |
| [Dashi PPT](skills/dashi_ppt/SKILL.md) | Build polished presentation decks in 12 visual themes, editable in the browser and exportable as HTML, PDF or real editable PPTX. |
| [Data Visualization](skills/data_visualization/SKILL.md) | Turn data into the simplest chart that answers the reader question, with one palette, one scale and verified numbers. |
| [Public Speaking](skills/public_speaking/SKILL.md) | Build, improve, prepare or rehearse a talk around one thread with three arguments, planned attention hooks and a strong close. |
| [Python Office Automation](skills/python_office_automation/SKILL.md) | Automate Excel, Word and PDF office work with small reviewed Python scripts, checked formulas and safe saves on shared files. |
| [Resume and Interview](skills/resume_interview/SKILL.md) | Write an ATS friendly resume with result based bullets and prepare coding, system design, behavioral and salary interviews step by step. |

### Development and AI tools (10)

| Skill | Description |
|---|---|
| [Account Security Notice Triage](skills/account_security_notice_triage/SKILL.md) | Triage an unknown app, login or authorization in an account security notice: identify what it is, cross-check recent signups, then give proportionate revoke and recovery steps. |
| [AI Model Entitlement Check](skills/ai_model_entitlement_check/SKILL.md) | Verify region, plan channel, billing route, quota and verification gates before recommending or paying for an AI model, and state what a relay test can and cannot prove. |
| [Find Skills](skills/find_skills/SKILL.md) | Discover and install agent skills for any task, by searching skills.sh and GitHub, verifying quality, and adapting the chosen skill to Muse. |
| [Free API Credit Check-In](skills/free_api_credit_checkin/SKILL.md) | Register free daily check-in API credit sites, prove the credits actually spend in a supported client, and report balances with a spend-first order. |
| [Loop Engineering](skills/loop_engineering/SKILL.md) | Design guardrailed agentic loops from five patterns, with stop conditions, caps and a separate evaluator, built on cron jobs and subagents. |
| [Paired PC Task Preflight](skills/paired_pc_task_preflight/SKILL.md) | Before promising a task on the user's paired PC, prove the exact control, capture or local-hardware primitive, state its ceiling up front, and diagnose a dropped connection by layer. |
| [Prompt Engineering](skills/prompt_engineering/SKILL.md) | Write better prompts with few shot examples, step by step reasoning, layered structure, testing and failure handling. |
| [Skill Creator](skills/skill_creator/SKILL.md) | Create a new Muse skill from scratch, improve an existing one, and test it with test prompts and evaluation before saving it. |
| [Validate User Run Config](skills/validate_user_run_config/SKILL.md) | Validate a config, key binding or script file before the user runs it on their own machine, so duplicate bindings, native and mod key collisions and unverified mappings are caught before delivery. |
| [Web Scraping with Scrapling](skills/web_scraping_scrapling/SKILL.md) | Collect structured public web data for price checks, market research and trend tracking, using Muse tools first and Scrapling only as a reviewed script. |

<!-- END GENERATED SKILL INDEX -->
