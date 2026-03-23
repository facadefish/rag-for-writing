# 标签与里程碑策略

## 标签体系
- 类型：`type/bug`、`type/feature`、`type/question`
- 优先级：`priority/high`、`priority/medium`、`priority/low`
- 状态：`status/triage`、`status/in-progress`、`status/blocked`
- 社区：`good first issue`、`help wanted`

## 里程碑建议
- `v0.1.0`: 开源基线发布
- `v0.2.0`: 稳定性与测试覆盖增强
- `v0.3.0`: 插件扩展与生态能力
- `v1.0.0`: 稳定 API 与生产基线

## 维护规则
- 每个 Issue 至少包含一个类型标签和一个状态标签
- 高优先级问题必须绑定当前里程碑
- 合并 PR 后同步更新里程碑进度
- 每个发布周期清理未分类标签与失效里程碑项
