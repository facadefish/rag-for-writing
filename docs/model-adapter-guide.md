# 模型接入指南（OpenAI 兼容统一模式）

## 统一调用接口
- 统一上游客户端：`backend/model_hub/services/openai_compatible_client.py`
- 统一路由入口：`backend/model_hub/routing/repository/provider_repository.py`
- 统一业务调用：`select_model_route(task_type) -> generate_by_route(route, task_type, prompt)`
- 统一外部协议：`/v1/*` OpenAI 兼容端点

## 支持的 OpenAI 兼容端点
- `POST /v1/chat/completions`
- `POST /v1/responses`
- `GET /v1/responses/{response_id}`
- `POST /v1/responses/{response_id}/cancel`
- `DELETE /v1/responses/{response_id}`
- `GET /v1/responses/{response_id}/input_items`
- `GET /v1/models`
- `GET /v1/models/{model_id}`

## 快速切换模型
1. 复制模板：
   - `cp config/user.override.example.yaml config/user.override.yaml`
2. 在 `config/user.override.yaml` 调整任务路由字段：
   - `model_provider_default`
   - `model_name_default`
   - `model_provider_*` / `model_name_*`
3. 在 `.env` 配置对应 OpenAI 兼容服务的 API Key。
4. 也可通过请求中的 `model` 使用 `provider/model` 或 `provider:model` 前缀直达指定提供方。

## 新接入模型服务规范
1. 必须提供 OpenAI 兼容接口能力。
2. 不新增单厂商适配器、转换层或代理模块。
3. 仅在 `openai_compatible_client.py` 扩展提供方 `base_url/api_key` 映射与规则。
4. 在 `tests/integration/test_openai_compat_endpoints.py` 与 `tests/unit/test_openai_compatible_client.py` 补充兼容性测试。
5. 保持旧业务入口兼容，但内部统一走 OpenAI 兼容客户端。
