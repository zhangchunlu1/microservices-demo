# 📦 Microservices Demo (FastAPI + Docker + Nginx + Prometheus + Grafana)

一个基于 FastAPI + Docker Compose 构建的微服务项目，包含用户服务、订单服务、API 网关以及监控系统（Prometheus + Grafana）。

---

# 🚀 系统架构
            ┌──────────────┐
            │   Nginx      │
            │ API Gateway  │
            │  :8080       │
            └──────┬───────┘
                   │
    ┌──────────────┴──────────────┐
    │                             │
user-service (8001) order-service (8002)
    │                             │
    └────────── Prometheus ───────┘
                  ↓
               Grafana


---

# 🧱 服务列表

| 服务 | 地址 | 说明 |
|------|------|------|
| user-service | http://localhost:8001 | 用户服务 |
| order-service | http://localhost:8002 | 订单服务 |
| api-gateway (nginx) | http://localhost:8080 | API 统一入口 |
| prometheus | http://localhost:9090 | 指标监控 |
| grafana | http://localhost:3000 | 可视化监控 |

# 🧱 启动方式     
docker compose up --build -d