# 从目标到安装

准备完整的仓库目录，在根目录打开终端。CLI 使用 Python 3.10 及以上版本，只依赖标准库。Windows 上可以把 `python3` 换成 `py -3`，目标路径有空格时加双引号，例如 `--to "D:\Agent Tools\skills"`。

## 1. 搜索或浏览

双击 [index.html](index.html) 即可离线使用。按 `/` 聚焦搜索，组合分类和标签，按相关度、难度或耗时排序。点标题查看详情和相关技能，按 Esc 关闭。详情页复制的安装命令需要在完整仓库里执行。

```bash
python3 tools/skillctl.py list
python3 tools/skillctl.py categories
python3 tools/skillctl.py search "游戏 VRAM 卡顿" --category 游戏与硬件 --tag 性能优化 --limit 5
python3 tools/skillctl.py search "基金 存钱" --json
python3 tools/skillctl.py search --category "Work and knowledge"
python3 tools/skillctl.py show pc_build_config
```

搜索结果保留英文名。`--json` 返回数组，`score` 是本次查询内用于排序的分数，`matched` 是命中的分词。只指定分类或标签时，结果按英文名排列。无命中退出码为 1。

## 2. 生成执行计划

```bash
python3 tools/skillctl.py recommend "我想做抖音短视频涨粉"
python3 tools/skillctl.py recommend "给旁白视频做字幕" --limit 3 --json
```

推荐默认最多选 4 个直接命中项，剔除分数低于首项四分之一的弱匹配。再递归加入 `requires`，按前置优先排序，同一技能只计算一次。`--limit` 不限制额外前置。计划只给出顺序、原因和估算时间，不执行工作流。

## 3. 单独安装或按场景安装

```bash
python3 tools/skillctl.py install pc_build_config --to ~/.agent/skills
python3 tools/skillctl.py profile list
python3 tools/skillctl.py profile show short-video
python3 tools/skillctl.py profile install short-video --to ~/.agent/skills
```

`install --profile short-video` 与 `profile install short-video` 等效。每次只需执行一种。包名也可换成中文名，如 `毕业论文`。单技能安装只复制指定目录。各场景包的用途见下表，具体步骤见 `profile show`。

| 场景 | ID | 起点与产出 |
|---|---|---|
| 短视频创作者 | short-video | 起号定位到发帖前复核 |
| 毕业论文 | thesis | 材料提炼、问卷到答辩 |
| 期末复习 | finals | 课件考点到每日回忆练习 |
| 个人理财 | finance | 目标规划到月末对账 |
| 游戏玩家 | gaming | 存档备份到游戏录屏 |
| 英语学习 | english | 口语定级到演讲排练 |

安装器会先检查整包冲突。目标已存在时默认拒绝覆盖。确认需要替换才使用 `--force`。安装后让 Agent 阅读目标目录下的 `<name>/SKILL.md`。平台专用工具、外部数据和账号权限需由运行环境提供。

## 4. 查看、更新、回滚和卸载

```bash
python3 tools/skillctl.py status --to ~/.agent/skills
python3 tools/skillctl.py update pc_build_config --to ~/.agent/skills
python3 tools/skillctl.py rollback pc_build_config --to ~/.agent/skills
python3 tools/skillctl.py uninstall pc_build_config --to ~/.agent/skills
```

- `skills.lock.json` 保存名称、来源版本、目录 SHA-256 和逐文件摘要。`status` 优先报告本地差异，再与当前仓库目录比对。可加技能名和 `--json`。
- `update` 和覆盖安装会把整个旧目录移到 `.skillctl-backups`，包括新加的本地文件。更新后的目录以源包为准。回滚会恢复备份与原锁记录。回滚前若又编辑了当前目录，先把改动另存到目录外。
- 卸载前若有已登记文件被改动，默认停止并列出文件。明确要丢弃这些改动才加 `--force`。未登记文件和历史备份始终保留。
- 旧版手动复制的目录不在锁中。对该目录执行一次 `update` 可备份并纳入管理，回滚到手动版本后解除登记。

## 5. 导出到其他工具

```bash
python3 tools/skillctl.py export video_script_hooks voiceover_storyboard --format all --to ./exports
```

建议选空目录，导出拒绝覆盖同名文件。`--format` 可选 `codex`、`claude`、`cursor` 或 `all`。Codex 读取 `AGENTS.md` 及其链接的工作流，Claude Code 使用 `.claude/skills/<name>/SKILL.md`，Cursor 使用 `.cursor/rules/<name>.mdc`。先读 `EXPORT.md`，再合并到个人项目，保留原有规则和权限约束。
