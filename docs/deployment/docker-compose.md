# Docker Compose 部署手册

1. 复制环境变量模板为 `.env`
2. 执行 `docker compose up --build`
3. 验证 `http://localhost:8000/health`
4. 前端访问 `http://localhost:5173`
