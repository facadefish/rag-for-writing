# 模型路由 API 文档

## 概览
- 基础路径：`/api/v1/models`
- 目标：根据任务类型自动路由到对应模型提供方与模型，并返回生成结果与质量分

## 1) 生成文本

### 请求
- 方法：`POST`
- 路径：`/api/v1/models/generate`
- Header：`Content-Type: application/json`

### 请求体
```json
{
  "task_type": "rewrite",
  "prompt": "请润色下面这段文字",
  "context": "业务背景信息"
}
```

### 响应体
```json
{
  "provider": "deepseek",
  "model": "deepseek-chat",
  "content": "润色后的结果",
  "cached": false,
  "quality_score": 0.91
}
```

### 字段说明
- `task_type`: 任务类型，影响路由策略
- `prompt`: 用户主提示词
- `context`: 额外上下文
- `provider`: 命中的模型厂商
- `model`: 命中的模型标识
- `cached`: 是否命中缓存
- `quality_score`: 输出质量评分（0~1）

## 2) 用量统计

### 请求
- 方法：`GET`
- 路径：`/api/v1/models/usage`

### 响应体
```json
[
  {
    "model": "deepseek:deepseek-chat",
    "calls": 12,
    "tokens": 1860
  }
]
```

### 字段说明
- `model`: `provider:model` 维度统计键
- `calls`: 调用次数
- `tokens`: 近似 token 计量

## 路由策略说明
- 路由默认从 `MODEL_PROVIDER_DEFAULT` 与 `MODEL_NAME_DEFAULT` 读取。
- 支持按任务维度覆盖：
  - `MODEL_PROVIDER_CONTINUATION` / `MODEL_NAME_CONTINUATION`
  - `MODEL_PROVIDER_REWRITE` / `MODEL_NAME_REWRITE`
  - `MODEL_PROVIDER_OUTLINE` / `MODEL_NAME_OUTLINE`
  - `MODEL_PROVIDER_REVIEW` / `MODEL_NAME_REVIEW`

## 兼容性说明
- API 路径与字段保持兼容。
- 内部由 controller/service/repository 分层接管，不影响调用方。
