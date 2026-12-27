# Contributing

欢迎提交新技能、修正工作流或补充检查清单。

1. 先查找相近工作流，再按[编写指南](docs/authoring-a-skill.md)维护 `skills/<name>/SKILL.md` 和 `skill.yaml`。保留已有名称。
2. 确认分类、标签、相关链接与必需前置。修改场景包时核对 `profiles.json` 的顺序。
3. 借鉴公开方法时在正文保留来源并更新 `ATTRIBUTION.md`。不要提交密钥、个人数据或未获许可的素材。
4. 运行下列命令，检查生成结果。将源文件、生成文件以及 `CHANGELOG.md` 中的用户可见改动一起提交。

```bash
python3 tools/build_catalog.py
python3 tools/quality_report.py
python3 tools/validate_skills.py
python3 tools/build_catalog.py --check
```

CI 还会执行已有的单元测试。请勿手工修改 README 或网站中的生成区域。
