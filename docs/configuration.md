# 配置系统说明

## 1. 分层配置机制

系统按以下优先级合并配置，后者覆盖前者：

1. `config/default.yaml`（默认配置）
2. `config/{APP_ENV}.yaml`（环境特定配置）
3. 环境变量（`.env` 与进程环境）
4. `CONFIG_USER_FILE` 指向的用户自定义配置文件（最高优先级）

默认用户配置路径：`config/user.override.yaml`  
示例文件：`config/user.override.example.yaml`

## 2. 配置来源建议

- 默认值：放在 `config/default.yaml`
- 环境差异：放在 `config/development.yaml`、`config/test.yaml`、`config/production.yaml`
- 敏感参数：放在 `.env`，不要提交真实值
- 个性化覆盖：复制 `config/user.override.example.yaml` 为 `config/user.override.yaml`
- 环境变量模板：`.env.development.example`、`.env.test.example`、`.env.production.example`

## 3. 参数定义总览

| 参数名 | 类型 | 取值范围/约束 | 作用 | 修改建议 |
|---|---|---|---|---|
| `APP_NAME` | string | 非空 | 应用标识 | 保持短横线风格，便于日志检索 |
| `APP_ENV` | enum | `development`/`test`/`production` | 选择环境配置层 | 生产必须设为 `production` |
| `LOG_LEVEL` | enum | `DEBUG`/`INFO`/`WARNING`/`ERROR`/`CRITICAL` | 日志级别 | 生产推荐 `WARNING` |
| `POSTGRES_HOST` | string | 非空 | PostgreSQL 地址 | Docker 推荐 `postgres` |
| `POSTGRES_PORT` | int | 1-65535 | PostgreSQL 端口 | 默认 5432 |
| `POSTGRES_DB` | string | 非空 | PostgreSQL 数据库名 | 与迁移脚本保持一致 |
| `POSTGRES_USER` | string | 非空 | PostgreSQL 用户名 | 使用最小权限账户 |
| `POSTGRES_PASSWORD` | string | 非空 | PostgreSQL 密码 | 使用随机强密码 |
| `REDIS_HOST` | string | 非空 | Redis 地址 | Docker 推荐 `redis` |
| `REDIS_PORT` | int | 1-65535 | Redis 端口 | 默认 6379 |
| `QDRANT_HOST` | string | 非空 | Qdrant 地址 | Docker 推荐 `qdrant` |
| `QDRANT_PORT` | int | 1-65535 | Qdrant 端口 | 默认 6333 |
| `JWT_SECRET` | string | 长度>=12 | JWT 签名密钥 | 生产使用高强度随机值 |
| `JWT_ALGORITHM` | enum | `HS256`/`HS384`/`HS512` | JWT 算法 | 推荐 `HS256` |
| `JWT_EXPIRE_MINUTES` | int | 5-1440 | JWT 过期时间（分钟） | 建议 30-120 |
| `FERNET_KEY` | string | 长度>=8 | 敏感信息加解密种子 | 生产环境不要使用默认值 |
| `OPENAI_API_KEY` | string | 生产环境必填 | OpenAI 鉴权密钥 | 测试可留空，生产必填 |
| `OPENAI_BASE_URL` | URL | 合法 URL | OpenAI 接口地址 | 默认官方地址 |
| `OPENAI_MODEL_DEFAULT` | string | 非空 | 默认模型名 | 未命中任务类型时使用 |
| `OPENAI_MODEL_CONTINUATION` | string | 非空 | 续写任务模型 | 与续写质量目标一致 |
| `OPENAI_MODEL_REWRITE` | string | 非空 | 改写任务模型 | 可按成本和质量平衡调整 |
| `OPENAI_MODEL_OUTLINE` | string | 非空 | 大纲任务模型 | 推荐使用响应速度更快模型 |
| `OPENAI_MODEL_REVIEW` | string | 非空 | 审阅任务模型 | 推荐稳定性更高模型 |
| `GATEWAY_PORT` | int | 1-65535 | 网关端口 | 默认 8000 |
| `FRONTEND_PORT` | int | 1-65535 | 前端端口 | 默认 5173 |
| `CONFIG_USER_FILE` | path | 可读文件路径 | 用户覆盖配置文件路径 | 默认 `config/user.override.yaml` |

## 4. 配置验证机制

启动时通过 `backend/common/config.py` 自动执行：

- 配置文件存在性验证
- YAML 结构验证（顶层必须为键值映射）
- 类型验证（string/int/url）
- 范围验证（端口、过期时间）
- 枚举验证（环境、日志级别、JWT算法）
- 条件验证（生产环境必须设置 `OPENAI_API_KEY`）
- 任务模型验证（`OPENAI_MODEL_*` 必须为非空字符串）

手动校验命令：

```bash
python -m backend.common.config_validator
```

## 5. 错误处理与恢复建议

当配置无效或缺失时，系统会输出：

- 失败参数名
- 具体错误原因
- 恢复建议

推荐恢复流程：

1. 先恢复到 `config/default.yaml` + `.env.example`
2. 再按环境修改 `config/{APP_ENV}.yaml`
3. 最后在 `config/user.override.yaml` 增量覆盖
4. 运行 `python -m backend.common.config_validator` 确认通过
