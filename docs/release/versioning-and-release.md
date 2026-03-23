# 版本与发布策略

## 版本规范
- 采用 Semantic Versioning：`MAJOR.MINOR.PATCH`
- 破坏性变更仅在 MAJOR 发布
- 新功能向后兼容时使用 MINOR
- 缺陷修复使用 PATCH

## 提交流程
- 提交信息使用 Conventional Commits
- 合并到 `main` 前必须通过 CI 与审查
- Tag 命名使用 `vX.Y.Z`

## 发布流程
1. 完成里程碑范围内的 Issue
2. 合并发布候选 PR 并更新 `CHANGELOG.md`
3. 创建并推送版本标签 `vX.Y.Z`
4. 由 `release.yml` 自动生成发布说明并创建 Release
5. 发布后补充已知问题与回滚说明

## 发布说明模板
- Highlights
- New Features
- Fixes
- Breaking Changes
- Migration Notes
- Known Issues
