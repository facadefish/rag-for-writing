# 模型路由架构对比与迁移方案

## 分析范围
- 对比对象：OpenClaw 公共文档中模型选择、故障转移、配置热更新与运行治理机制
- 目标对象：RagForWriting `backend/model_hub` 模型路由层

## 对比结论

### 可扩展性差异
- OpenClaw：强调 `primary + fallbacks + auth profile rotation`，支持会话级模型切换与 profile 轮转。
- RagForWriting（迁移前）：仅支持 `task_type -> provider/model` 映射，缺少多模型回退链与 profile 轮转。
- RagForWriting（迁移后）：引入 `controller -> service -> repository -> model` 分层，路由策略与调用执行分离，并统一收敛到 OpenAI 兼容客户端。

### 可维护性差异
- OpenClaw：配置/运行策略集中到配置中心和命令体系，支持热更新与诊断命令。
- RagForWriting（迁移前）：API 层直接串接路由、缓存、调用、计量，职责耦合。
- RagForWriting（迁移后）：API 仅负责入参/出参；服务层编排；仓储层封装缓存、路由、provider、计量，单元可替换测试。

### 性能差异
- OpenClaw：强调 session stickiness、profile cooldown、fallback 策略与运行时可观测性。
- RagForWriting（迁移前）：具备基础缓存与重试，但缺少链路级中间件和压测自动化。
- RagForWriting（迁移后）：新增中间件链（提示词规范化、延迟记录）、PR 基准压测流水线、覆盖率门禁。

## 迁移后目录结构

```text
backend/model_hub/routing/
├─ controller/
│  └─ model_routing_controller.py
├─ service/
│  └─ model_routing_service.py
├─ repository/
│  ├─ route_repository.py
│  ├─ provider_repository.py
│  ├─ cache_repository.py
│  └─ metrics_repository.py
├─ middleware/
│  ├─ chain.py
│  └─ builtins.py
└─ model/
   └─ entities.py
```

## 兼容性策略
- 对外 API 不变：`POST /api/v1/models/generate`、`GET /api/v1/models/usage` 保持不变。
- 原入口不变：`backend/model_hub/api/models.py` 仍为请求入口，仅改为调用 controller。
- 旧调用兼容：`backend/model_hub/services/router.py`、`services/inference.py` 保留函数签名并转发到新分层。

## 时序图

```mermaid
sequenceDiagram
    participant Client
    participant API as models.py
    participant C as ModelRoutingController
    participant S as ModelRoutingService
    participant R as RouteRepository
    participant K as CacheRepository
    participant P as ProviderRepository
    participant M as MetricsRepository

    Client->>API: POST /api/v1/models/generate
    API->>C: generate(payload)
    C->>S: generate(task_type,prompt,context)
    S->>R: resolve(task_type)
    S->>K: get(cache_key)
    alt cache hit
        K-->>S: content
        S-->>C: GenerationResult(cached=true)
    else cache miss
        S->>P: generate(provider,model,prompt)
        P-->>S: content
        S->>K: set(cache_key, content)
        S->>M: record(provider:model, content)
        S-->>C: GenerationResult(cached=false)
    end
    C-->>API: GenerateResponse
    API-->>Client: 200 JSON
```

## 类图

```mermaid
classDiagram
    class ModelRoutingController {
      +generate(payload) GenerateResponse
      +usage() list
    }
    class ModelRoutingService {
      +select_route(task_type) RouteDecision
      +generate(task_type,prompt,context) GenerationResult
      +usage() list
    }
    class RouteRepository {
      +resolve(task_type) RouteDecision
    }
    class ProviderRepository {
      +generate(provider,model,task_type,prompt) str
    }
    class CacheRepository {
      +build_key(task_type,provider,model,prompt,context) str
      +get(key) str|None
      +set(key,value) None
    }
    class MetricsRepository {
      +record(provider,model,content) None
      +list_usage() list
    }
    class MiddlewareChain {
      +run(context,terminal) str
    }
    class RouteDecision
    class GenerationContext
    class GenerationResult

    ModelRoutingController --> ModelRoutingService
    ModelRoutingService --> RouteRepository
    ModelRoutingService --> ProviderRepository
    ModelRoutingService --> CacheRepository
    ModelRoutingService --> MetricsRepository
    ModelRoutingService --> MiddlewareChain
    RouteRepository --> RouteDecision
    ModelRoutingService --> GenerationContext
    ModelRoutingService --> GenerationResult
```

## 迁移执行步骤
1. 引入新分层目录并实现 controller/service/repository/model。
2. 将 API 逻辑迁移到 service 编排，保留原 API 路径与响应结构。
3. 使用 repository 隔离缓存、provider 与计量访问。
4. 增加中间件链处理可复用横切逻辑。
5. 添加分层单元测试、集成测试与 k6 基准压测脚本。
6. 在 CI 中增加覆盖率门禁与 benchmark artifact 输出。
