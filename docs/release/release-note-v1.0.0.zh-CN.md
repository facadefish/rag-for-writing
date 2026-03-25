# RagForWriting v1.0.0 发布说明

## Highlights
- 完成模型接入统一化，正式切换为 OpenAI 兼容协议优先架构。
- 提供 `/v1` 标准端点集，支持业务无侵入切换模型服务。
- 初始化流程升级为开箱即用，一键启动并自动完成最小准备。

## New Features
- 新增 OpenAI 兼容端点：
  - `POST /v1/chat/completions`
  - `POST /v1/responses`
  - `GET /v1/responses/{response_id}`
  - `POST /v1/responses/{response_id}/cancel`
  - `DELETE /v1/responses/{response_id}`
  - `GET /v1/responses/{response_id}/input_items`
  - `GET /v1/models`
  - `GET /v1/models/{model_id}`
- 新增统一上游调用客户端：`backend/model_hub/services/openai_compatible_client.py`
- 新增兼容性测试集与统一接入规范文档。

## Fixes
- 统一认证头校验、错误对象格式与流式输出行为。
- 修正文档中旧术语与历史描述，确保与当前架构一致。

## Breaking Changes
- 移除 `backend/model_hub/services/providers/` 下按厂商拆分的适配器实现。
- 若有外部代码直接依赖上述旧模块，需要迁移到统一兼容客户端。

## Migration Notes
- 推荐使用 `/v1/*` 端点作为默认集成入口。
- `/api/v1/models/generate` 仍可用，但作为兼容桥接入口维护。
- 单元测试文件已重命名为 `tests/unit/test_openai_compatible_client.py`。

## Known Issues
- 首次本地启动受网络环境影响，镜像与依赖拉取可能耗时较长。
