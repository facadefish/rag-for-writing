# 项目目录结构图（交付基线）

以下结构与当前文件系统一一对应（基于 `find . -print | sort` 生成并人工标注职责）。

```text
RagForWriting/
├─ .env.example                          # 环境变量模板（关键配置）
├─ .gitignore                            # Git忽略规则
├─ README.md                             # 项目总说明与运行指南
├─ docker-compose.yml                    # 容器编排（关键配置）
├─ pytest.ini                            # Pytest配置（关键配置）
├─ config/                               # 分层配置文件
│  ├─ default.yaml                       # 默认配置层（关键配置）
│  ├─ development.yaml                   # 开发环境配置层
│  ├─ test.yaml                          # 测试环境配置层
│  ├─ production.yaml                    # 生产环境配置层
│  └─ user.override.example.yaml         # 用户自定义配置示例
├─ backend/                              # 后端微服务源码
│  ├─ Dockerfile                         # 后端镜像构建（关键配置）
│  ├─ __init__.py
│  ├─ requirements.txt                   # Python依赖清单（关键配置）
│  ├─ common/                            # 公共能力：配置/鉴权/加密/日志
│  │  ├─ __init__.py
│  │  ├─ config.py
│  │  ├─ crypto.py
│  │  ├─ logging.py
│  │  ├─ security.py
│  │  └─ schemas/
│  │     ├─ __init__.py
│  │     └─ base.py
│  ├─ gateway/                           # 网关服务
│  │  ├─ __init__.py
│  │  └─ main.py
│  ├─ user_service/                      # 用户与RBAC服务
│  │  ├─ __init__.py
│  │  ├─ main.py
│  │  ├─ api/
│  │  │  ├─ __init__.py
│  │  │  ├─ auth.py
│  │  │  ├─ roles.py
│  │  │  └─ users.py
│  │  └─ models/
│  │     ├─ __init__.py
│  │     ├─ schemas.py
│  │     └─ store.py
│  ├─ knowledge_service/                 # 知识库管理与检索服务
│  │  ├─ __init__.py
│  │  ├─ main.py
│  │  ├─ models.py
│  │  ├─ api/
│  │  │  ├─ __init__.py
│  │  │  ├─ documents.py
│  │  │  ├─ knowledge_bases.py
│  │  │  └─ search.py
│  │  ├─ repos/
│  │  │  ├─ __init__.py
│  │  │  ├─ postgres_repo.py
│  │  │  └─ qdrant_repo.py
│  │  └─ services/
│  │     ├─ __init__.py
│  │     ├─ chunking.py
│  │     ├─ embedding.py
│  │     ├─ retrieval.py
│  │     ├─ versioning.py
│  │     └─ importers/
│  │        ├─ __init__.py
│  │        ├─ docx_importer.py
│  │        ├─ markdown_importer.py
│  │        ├─ pdf_importer.py
│  │        └─ txt_importer.py
│  ├─ writing_service/                   # 智能写作服务
│  │  ├─ __init__.py
│  │  ├─ main.py
│  │  ├─ models.py
│  │  ├─ api/
│  │  │  ├─ __init__.py
│  │  │  └─ writing.py
│  │  └─ services/
│  │     ├─ __init__.py
│  │     ├─ assistant_tools.py
│  │     ├─ continuation.py
│  │     ├─ knowledge_guard.py
│  │     └─ style_rewrite.py
│  ├─ review_service/                    # 文档审阅服务
│  │  ├─ __init__.py
│  │  ├─ main.py
│  │  ├─ models.py
│  │  ├─ api/
│  │  │  ├─ __init__.py
│  │  │  └─ review.py
│  │  └─ services/
│  │     ├─ __init__.py
│  │     ├─ enhancement_layer.py
│  │     ├─ grammar_layer.py
│  │     ├─ knowledge_layer.py
│  │     ├─ parser.py
│  │     ├─ report_builder.py
│  │     └─ rules_engine.py
│  ├─ model_hub/                         # 模型管理中枢
│  │  ├─ __init__.py
│  │  ├─ main.py
│  │  ├─ models.py
│  │  ├─ api/
│  │  │  ├─ __init__.py
│  │  │  └─ models.py
│  │  └─ services/
│  │     ├─ __init__.py
│  │     ├─ cache.py
│  │     ├─ quality_eval.py
│  │     ├─ router.py
│  │     ├─ usage_metering.py
│  │     └─ providers/
│  │        ├─ __init__.py
│  │        └─ openai_provider.py
│  ├─ collab_service/                    # 实时协作服务
│  │  ├─ __init__.py
│  │  ├─ main.py
│  │  └─ ws.py
│  └─ db/                                # 数据脚本与模型说明
│     ├─ schema.md
│     └─ migrations/
│        └─ 001_init.sql
├─ frontend/                             # 前端业务源码
│  ├─ Dockerfile                         # 前端镜像构建（关键配置）
│  ├─ index.html                         # 模板入口（静态模板）
│  ├─ package.json                       # Node依赖（关键配置）
│  ├─ tsconfig.json                      # TS编译配置（关键配置）
│  ├─ vite.config.ts                     # Vite配置（关键配置）
│  └─ src/
│     ├─ main.tsx                        # 前端入口
│     ├─ api/
│     │  └─ client.ts
│     ├─ app/
│     │  └─ router.tsx
│     ├─ components/
│     │  ├─ RealtimeStatus.tsx
│     │  └─ VersionDiffViewer.tsx
│     └─ pages/
│        ├─ KnowledgeBasePage.tsx
│        ├─ ModelCenterPage.tsx
│        ├─ ReportPage.tsx
│        ├─ ReviewPage.tsx
│        └─ WritingPage.tsx
├─ tests/                                # 测试资产
│  ├─ unit/
│  │  ├─ test_chunking.py
│  │  └─ test_router.py
│  ├─ integration/
│  │  └─ test_health_endpoints.py
│  ├─ load/
│  │  └─ k6/
│  │     └─ gateway-health.js
│  └─ ab/
│     └─ ab_prompt_compare.py
├─ docs/                                 # 交付文档
│  ├─ api/
│  │  └─ openapi.yaml
│  ├─ deployment/
│  │  ├─ docker-compose.md
│  │  └─ k8s/
│  │     └─ README.md
│  ├─ perf/
│  │  └─ perf-report-template.md
│  ├─ sdk/
│  │  └─ python-sdk-guide.md
│  ├─ user/
│  │  ├─ user-manual.md
│  │  └─ video-tutorial.md
│  ├─ configuration.md                   # 配置参数手册与校验机制说明
│  └─ delivery/                          # 本次交付前自检文档
│     ├─ project-structure.md
│     └─ preflight-selfcheck.md
└─ sdk/
   └─ python/
      └─ client.py
```

## 静态资源与模板位置

- 前端模板文件：`frontend/index.html`
- 前端静态入口代码：`frontend/src/main.tsx`
- 文档模板：
  - 性能报告模板：`docs/perf/perf-report-template.md`
  - 视频教程脚本模板：`docs/user/video-tutorial.md`
