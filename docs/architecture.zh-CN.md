# 架构说明

## 系统形态
RagForWriting 采用微服务架构，以 API 网关作为统一入口。

## 核心服务
- `gateway`：统一接入与路由转发
- `user_service`：用户认证、授权与账户管理
- `knowledge_service`：知识库管理、文档导入、切分与检索
- `writing_service`：写作辅助、续写与风格改写
- `review_service`：审阅流程、规则引擎与模型增强分析
- `model_hub`：模型路由、缓存、质量评估、调用计量
- `collab_service`：实时协作通道

## 请求链路
1. 前端请求进入 `gateway`。
2. `gateway` 按路由分发至目标业务服务。
3. 业务服务按需调用 `knowledge_service` 与 `model_hub`。
4. `model_hub` 负责模型选择、缓存策略与用量计量。
5. 结果通过网关返回前端，并可由协作服务进行广播。

## 数据与依赖
- PostgreSQL：结构化数据持久化
- Redis：缓存与临时状态
- Qdrant：向量检索存储
- OpenAI 兼容提供方：模型推理

## 前端结构
- `src/pages`：业务页面
- `src/components`：复用组件
- `src/api/client.ts`：统一 API 客户端
- `src/app/router.tsx`：路由定义

## 扩展原则
- 保持服务边界清晰稳定。
- 新模型提供方通过 `model_hub/services/openai_compatible_client.py` 的统一配置扩展。
- 新文档格式通过 `knowledge_service/services/importers` 扩展。
- 外部接口变更优先保持向后兼容。
