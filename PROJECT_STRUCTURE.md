# 项目目录结构

## 整体结构

```
learn_platform/
├── backend/                          # 后端 FastAPI 项目
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                   # FastAPI 入口文件
│   │   ├── config/                   # 配置文件目录
│   │   │   ├── __init__.py
│   │   │   ├── settings.py           # 项目配置（读取 .env）
│   │   │   └── database.py           # 数据库配置（SQLAlchemy）
│   │   ├── models/                   # 数据模型层
│   │   │   ├── __init__.py
│   │   │   └── base.py               # 基础模型（包含通用字段）
│   │   ├── schemas/                  # Pydantic 模型层
│   │   │   ├── __init__.py
│   │   │   └── health.py             # 健康检查相关 Schema
│   │   ├── services/                 # 业务逻辑层
│   │   │   ├── __init__.py
│   │   │   └── health_service.py     # 健康检查服务
│   │   ├── routers/                  # 路由层
│   │   │   ├── __init__.py
│   │   │   └── health.py             # 健康检查路由
│   │   └── utils/                    # 工具类目录
│   │       ├── __init__.py
│   │       └── redis_client.py       # Redis 工具类封装
│   ├── .env                          # 环境变量配置（真实配置）
│   ├── .env.example                  # 环境变量示例（参考模板）
│   └── requirements.txt              # Python 依赖清单
│
├── frontend/                         # 前端 Vue3 项目
│   ├── src/
│   │   ├── main.js                   # 入口文件
│   │   ├── App.vue                   # 根组件
│   │   ├── api/                      # API 接口封装
│   │   │   └── request.js            # Axios 封装
│   │   ├── router/                   # 路由配置
│   │   │   └── index.js
│   │   └── views/                    # 页面视图
│   │       └── HomeView.vue          # 首页（健康检查测试页面）
│   ├── index.html                    # HTML 模板
│   ├── package.json                  # 前端依赖配置
│   └── vite.config.js                # Vite 配置（含代理）
│
├── PROJECT_STRUCTURE.md              # 项目结构说明（本文件）
├── SETUP_GUIDE.md                    # 完整搭建指南
├── .gitignore                        # Git 忽略文件
└── LICENSE                           # 许可证
```

## 目录说明

### 后端目录 (backend/)

#### app/config/ - 配置层
- `settings.py`: 使用 pydantic-settings 管理环境变量，从 .env 文件读取配置
- `database.py`: SQLAlchemy 配置，包含数据库连接池、会话管理、连接测试

#### app/models/ - 数据模型层
- `base.py`: 基础模型，包含 id、created_at、updated_at 通用字段

#### app/schemas/ - Schema 层
- `health.py`: 健康检查相关的 Pydantic 模型，用于请求/响应数据验证

#### app/services/ - 业务逻辑层
- `health_service.py`: 健康检查业务逻辑，包含后端状态、数据库连接、Redis 连接检查

#### app/routers/ - 路由层
- `health.py`: 健康检查相关路由，包含以下接口：
  - `GET /api/v1/health` - 后端健康检查
  - `GET /api/v1/health/db` - 数据库连接检查
  - `GET /api/v1/health/redis` - Redis 连接检查
  - `GET /api/v1/health/full` - 完整健康检查
  - `GET /api/v1/health/redis/test` - Redis 读写测试

#### app/utils/ - 工具类
- `redis_client.py`: Redis 客户端封装，提供连接池管理和常用操作方法

#### app/main.py - 入口文件
- FastAPI 应用创建
- CORS 中间件配置
- 路由注册
- 数据库表自动创建（lifespan）

---

### 前端目录 (frontend/)

#### src/api/ - API 封装
- `request.js`: Axios 实例封装，包含：
  - 基础配置（baseURL、timeout、headers）
  - 请求拦截器
  - 响应拦截器（统一错误处理）
  - 健康检查 API 封装

#### src/router/ - 路由配置
- `index.js`: Vue Router 配置，当前包含首页路由

#### src/views/ - 页面视图
- `HomeView.vue`: 首页，包含：
  - 整体健康状态展示
  - 数据库连接状态
  - Redis 连接状态
  - 操作测试按钮
  - 跨域连通说明

#### vite.config.js - Vite 配置
- Vue 插件配置
- 路径别名（@ -> src）
- 开发服务器配置（端口 5173）
- 代理配置（/api -> http://localhost:8000）

---

## 技术栈版本

### 后端
- Python: 3.8+
- FastAPI: 0.109.0
- Uvicorn: 0.27.0
- SQLAlchemy: 2.0.25
- PyMySQL: 1.1.0
- Redis: 5.0.1
- Pydantic: 2.5.3
- Pydantic Settings: 2.1.0

### 前端
- Vue: 3.4.0
- Vue Router: 4.2.0
- Vite: 5.0.0
- Axios: 1.6.0

### 中间件
- MySQL: 8.0+
- Redis: 6.0+
