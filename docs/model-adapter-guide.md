# 模型适配与接入指南

## 统一调用接口
- 统一入口：`backend/model_hub/services/inference.py`
- 统一请求结构：`AdapterRequest(provider, model, prompt, task_type)`
- 统一消息格式：`AdapterRequest.messages` 支持 OpenAI `messages` 结构
- 统一路由：`select_model_route(task_type)` 返回 `provider + model`

## 已支持适配器
- OpenAI：`openai_adapter.py`
- DeepSeek：`deepseek_adapter.py`
- GLM：`glm_adapter.py`
- Kimi：`kimi_adapter.py`
- Claude：`claude_adapter.py`

## 快速切换模型
1. 复制模板：
   - `cp config/model.providers.example.yaml config/user.override.yaml`
2. 在 `config/user.override.yaml` 调整以下字段：
   - `model_provider_default`
   - `model_name_default`
   - `model_provider_*` / `model_name_*`
3. 在 `.env` 中填入对应 API Key。

## 新增适配器规范
1. 在 `backend/model_hub/services/providers/` 新建 `<vendor>_adapter.py`。
2. 继承 `BaseModelAdapter` 并实现：
   - `build_headers`
   - `build_payload`
   - `parse_response`
3. 在 `providers/__init__.py` 注册到 `ADAPTERS`。
4. 在 `tests/unit` 或 `tests/integration` 增加对应测试。
5. 通过 CI 中 `adapter-contract-check` 校验。
