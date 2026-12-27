# 编写和维护技能

## 先确定任务边界

一个目录只解决一个可复用任务。先用 `python3 tools/skillctl.py search` 搜索相近工作流，明确新技能的触发条件、必需输入和最终交付物。目录名用小写英文字母开头，后续可用数字和下划线，避开 Windows 保留名。已有技能名是安装、引用和回滚的稳定标识。

## 写技能卡

在 `skills/meeting_actions/skill.yaml` 中可用下列格式。每行一个键，值为双引号包围的单行字符串，内部双引号用 JSON 转义。多值字段用半角逗号分隔。不要使用 YAML 列表、块标量或行尾注释。

```yaml
name: "meeting_actions"
title: "Meeting Action Tracker"
description: "Extract agreed actions, owners and due dates from meeting notes and flag unresolved decisions."
category: "办公与职场"
title_zh: "把会议纪要整理成待办表"
description_zh: "从会议记录中提取已确认的行动、责任人和截止日，把尚未拍板的事项单独列出。"
keywords_zh: "会议纪要,谁来做,待办事项,任务分配,截止日期,开完会要做什么"
tags: "资料整理,行动计划,写作"
related: "human_first_writing,python_office_automation"
requires: ""
difficulty: "1"
minutes: "15"
```

| 字段 | 填写要求 |
|---|---|
| name、title、description | 名称必须等于目录名。英文标题简短，英文简介不少于 40 个字符，说明用途和产出。 |
| title_zh、description_zh | 全库唯一的中文标题，一句能让读者判断是否适用的中文简介。 |
| keywords_zh | 5–10 项，加入真实问法、俗称、同义词和必要的产品名。 |
| category | 从下表选一类。分类体系调整后，每类至少留有 3 个技能。 |
| tags | 3–6 项，优先复用现有跨分类标签。 |
| related | 2–4 个用户接下来可能用到的技能，可互相推荐。 |
| requires | 0–2 个必须优先完成的技能，无前置写 `""`。所有前置边须组成有向无环图。 |
| difficulty、minutes | 难度 1 入门、2 进阶、3 高阶。分钟数用正整数，估算完成一轮的主动操作时间。 |
| legacy_category | 仅用于迁移已有技能，保留旧分类名。新技能可省略。 |

| 分类 | 适用任务 |
|---|---|
| 视频制作 | 口播、字幕、分镜、剪辑和生成提示词 |
| 自媒体与增长 | 选题、账号定位、投放前检查和留存复盘 |
| 研究与写作 | 资料核验、调研、问卷、撰稿和评审 |
| 学习与考试 | 复习、语言学习、翻译和记忆训练 |
| 理财与消费 | 预算、订阅、财报、持仓和账单 |
| 健康与生活 | 健康记录、家务、习惯和日常事务 |
| 旅行与摄影 | 出行规划、拍摄、选片和投稿 |
| 游戏与硬件 | 主机配置、性能、模组、键位和存档 |
| 办公与职场 | 视觉设计、演示、数据、文档和求职 |
| 开发与 AI 工具 | 智能体、工具配置、权限和自动化开发 |

引用使用准确的英文名，不可自引或在同一字段里重复。不要把可选的搭配项当作执行前提。校验器会打印前置环的完整路径。

## 编写工作流

在同目录 `SKILL.md` 首行写 Markdown 标题。建议按下面的六节写，便于 Agent 执行和维护者复核。

1. **触发场景** 给出任务原话和不适用的相邻任务。
2. **输入清单** 区分必填、选填、缺失时要追问的内容。
3. **编号步骤** 每步交代动作和传给下一步的结果。
4. **验证检查** 写清验收依据与失败后的处理方式。
5. **交付物** 给出具体字段、文件格式或一行真实结构的示例。
6. **红线** 说明何时停止，涉及发布、付款或数据外发时写明授权要求。

保留上游方法的来源并更新 [ATTRIBUTION.md](../ATTRIBUTION.md)。不要提交密钥、私人资料或未获授权的素材。若技能属于现有场景包，在 `profiles.json` 的 `skills` 数组中按执行顺序列出 5–8 个不重复的技能，包括必需前置。包的 `id` 应稳定，另填中文名和一句话用途。

## 生成与提交

```bash
python3 tools/build_catalog.py
python3 tools/quality_report.py
python3 tools/validate_skills.py
python3 tools/build_catalog.py --check
```

第一条命令读取技能卡、正文和场景包，更新目录、倒排索引、双语 README 和站内数据。第二条命令从技能原文生成[质量报告](quality-report.md)。最后两条检查结构与生成文件。把源文件和派生文件一起提交，面向用户的变化写入 [CHANGELOG.md](../CHANGELOG.md) 的 Unreleased 段。保留 README 的 `SKILL COUNT`、`SKILL INDEX` 和页面的 `SKILL DATA` 标记，手写内容放在标记之外。
