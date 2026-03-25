# 模型 API 统一接入规范（OpenAI 兼容）

## 目标

- 所有模型服务统一按 OpenAI API 协议接入
- 业务侧仅依赖 OpenAI 风格请求，不感知具体厂商
- 切换模型或厂商无需改动业务代码

## 强制规范

### 认证

- 入站认证必须使用 `Authorization: Bearer <token>`
- 缺失或格式非法时返回 `401` 与 OpenAI 风格错误体

### 请求与响应结构

- `POST /v1/chat/completions`：遵循 OpenAI Chat Completions 请求与响应格式
- `POST /v1/responses`：遵循 OpenAI Responses API 请求与响应格式
- 所有成功响应保持 OpenAI `object`、`id`、`model` 等字段约定

### 错误协议

- 错误体统一格式：
  - `{"error":{"message":"...","type":"...","param":null,"code":"..."}}`
- 透传上游 OpenAI 风格错误对象；非标准错误统一归一化为上述结构

### 流式输出

- `POST /v1/chat/completions` 当 `stream=true` 时返回 `text/event-stream`
- 事件流遵循 `data: ...` 分片并以 `data: [DONE]` 结束

## 端点覆盖范围

### Chat Completions

- `POST /v1/chat/completions`

### Responses API

- `POST /v1/responses`
- `GET /v1/responses/{response_id}`
- `POST /v1/responses/{response_id}/cancel`
- `DELETE /v1/responses/{response_id}`
- `GET /v1/responses/{response_id}/input_items`

### Models

- `GET /v1/models`
- `GET /v1/models/{model_id}`

## 代码实现约束

- 统一使用单一 OpenAI 兼容客户端 `backend/model_hub/services/openai_compatible_client.py`
- 禁止为单厂商新增专属适配器、请求转换层或代理模块
- 兼容业务入口 `/api/v1/models/generate` 仅作为协议桥接，内部调用同一兼容客户端

## 模型切换规则

- 优先读取请求中的 `model`
- 支持 `provider/model` 或 `provider:model` 前缀直达指定厂商
- 未显式指定时按任务类型映射到默认路由配置

## 兼容性测试

- 集成测试覆盖上述全部 `/v1/*` 端点与认证行为
- 覆盖流式与非流式输出行为
- 覆盖错误归一化行为与兼容入口桥接行为

测试文件：
- `tests/integration/test_openai_compat_endpoints.py`
- `tests/integration/test_model_generate_endpoint.py`
- `tests/unit/test_openai_compatible_client.py`
