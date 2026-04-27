# 完整搭建指南

## 目录

1. [环境准备](#1-环境准备)
2. [MySQL 8.0 安装与配置](#2-mysql-80-安装与配置)
3. [Redis 安装与配置](#3-redis-安装与配置)
4. [后端 FastAPI 项目搭建](#4-后端-fastapi-项目搭建)
5. [前端 Vue3 项目搭建](#5-前端-vue3-项目搭建)
6. [前后端联调验证](#6-前后端联调验证)
7. [常见问题](#7-常见问题)

---

## 1. 环境准备

### 1.1 必需软件

| 软件 | 版本要求 | 下载地址 |
|------|----------|----------|
| Python | 3.8+ | https://www.python.org/downloads/ |
| Node.js | 18+ | https://nodejs.org/ |
| MySQL | 8.0+ | https://dev.mysql.com/downloads/ |
| Redis | 6.0+ | https://redis.io/download/ |

### 1.2 环境检查（Windows/Mac 通用）

```bash
# 检查 Python
python --version
# 或
python3 --version

# 检查 pip
pip --version
# 或
pip3 --version

# 检查 Node.js
node --version

# 检查 npm
npm --version
```

---

## 2. MySQL 8.0 安装与配置

### 2.1 Windows 安装

1. 下载 MySQL 8.0 安装包：https://dev.mysql.com/downloads/installer/
2. 运行安装程序，选择 "Developer Default" 或 "Server only"
3. 安装过程中设置 root 密码（记住这个密码）
4. 安装完成后，MySQL 服务会自动启动

### 2.2 Mac 安装（使用 Homebrew）

```bash
# 安装 MySQL
brew install mysql@8.0

# 启动 MySQL 服务
brew services start mysql@8.0

# 安全配置（设置 root 密码）
mysql_secure_installation
```

### 2.3 验证 MySQL 连接

```bash
# 连接 MySQL（输入密码）
mysql -u root -p

# 查看版本
SELECT VERSION();

# 创建项目数据库
CREATE DATABASE learn_platform CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

# 退出
EXIT;
```

### 2.4 修改后端配置

编辑 `backend/.env` 文件，修改数据库连接信息：

```env
DATABASE_URL=mysql+pymysql://root:你的密码@localhost:3306/learn_platform
DATABASE_HOST=localhost
DATABASE_PORT=3306
DATABASE_USER=root
DATABASE_PASSWORD=你的密码
DATABASE_NAME=learn_platform
```

---

## 3. Redis 安装与配置

### 3.1 Windows 安装

**方法一：使用 Windows 版本（推荐）**

1. 下载 Redis Windows 版本：
   - 推荐使用：https://github.com/tporadowski/redis/releases
   - 下载 `Redis-x64-xxx.msi` 安装包

2. 运行安装程序，勾选 "Add Redis to PATH"

3. 安装完成后，Redis 服务会自动启动

**方法二：使用 Chocolatey**

```bash
# 安装 Chocolatey（以管理员身份运行 PowerShell）
Set-ExecutionPolicy Bypass -Scope Process -Force; [System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072; iex ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))

# 安装 Redis
choco install redis-64

# 启动 Redis
redis-server
```

### 3.2 Mac 安装（使用 Homebrew）

```bash
# 安装 Redis
brew install redis

# 启动 Redis 服务
brew services start redis

# 或者临时启动
redis-server
```

### 3.3 验证 Redis 连接

```bash
# 连接 Redis
redis-cli

# 测试连接
PING
# 应该返回: PONG

# 设置测试数据
SET test_key "hello redis"

# 读取测试数据
GET test_key
# 应该返回: "hello redis"

# 退出
EXIT
```

### 3.4 如果 Redis 有密码

编辑 `backend/.env` 文件，修改 Redis 配置：

```env
REDIS_HOST=localhost
REDIS_PORT=6379
REDIS_PASSWORD=你的密码  # 如果没有密码，留空
REDIS_DB=0
REDIS_URL=redis://:你的密码@localhost:6379/0  # 有密码时
```

---

## 4. 后端 FastAPI 项目搭建

### 4.1 进入后端目录

```bash
# 项目根目录
cd learn_platform/backend
```

### 4.2 创建虚拟环境（推荐）

**Windows:**
```bash
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
venv\Scripts\activate

# 或者使用 PowerShell
venv\Scripts\Activate.ps1
```

**Mac:**
```bash
# 创建虚拟环境
python3 -m venv venv

# 激活虚拟环境
source venv/bin/activate
```

### 4.3 安装依赖

```bash
# 升级 pip
pip install --upgrade pip

# 安装项目依赖
pip install -r requirements.txt

# 国内用户可以使用清华镜像加速
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 4.4 修改配置文件

确保 `backend/.env` 文件中的配置正确：

```env
PROJECT_NAME=Learn Platform
PROJECT_VERSION=1.0.0
DEBUG=True

# MySQL 配置（根据实际情况修改）
DATABASE_URL=mysql+pymysql://root:your_password@localhost:3306/learn_platform
DATABASE_HOST=localhost
DATABASE_PORT=3306
DATABASE_USER=root
DATABASE_PASSWORD=your_password
DATABASE_NAME=learn_platform

# Redis 配置
REDIS_HOST=localhost
REDIS_PORT=6379
REDIS_PASSWORD=
REDIS_DB=0
REDIS_URL=redis://localhost:6379/0

# CORS 跨域配置（允许的前端地址）
BACKEND_CORS_ORIGINS=["http://localhost:3000", "http://localhost:5173", "http://127.0.0.1:3000", "http://127.0.0.1:5173"]
```

### 4.5 启动后端服务

**方式一：使用 uvicorn 命令（推荐开发环境）**

```bash
# 在 backend 目录下
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**方式二：使用 Python 模块**

```bash
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 4.6 验证后端服务

启动后，打开浏览器访问以下地址：

| 地址 | 说明 |
|------|------|
| http://localhost:8000 | 根路径，显示项目信息 |
| http://localhost:8000/docs | Swagger 接口文档 |
| http://localhost:8000/redoc | ReDoc 接口文档 |
| http://localhost:8000/api/v1/health | 健康检查接口 |

测试接口：

```bash
# 测试健康检查
curl http://localhost:8000/api/v1/health

# 测试数据库连接
curl http://localhost:8000/api/v1/health/db

# 测试 Redis 连接
curl http://localhost:8000/api/v1/health/redis

# 完整健康检查
curl http://localhost:8000/api/v1/health/full
```

---

## 5. 前端 Vue3 项目搭建

### 5.1 进入前端目录

```bash
# 项目根目录
cd learn_platform/frontend
```

### 5.2 安装依赖

```bash
# 使用 npm
npm install

# 或者使用 yarn（如果已安装）
yarn install
```

**国内用户镜像加速：**

```bash
# 设置 npm 淘宝镜像
npm config set registry https://registry.npmmirror.com

# 然后安装
npm install
```

### 5.3 查看前端配置

`frontend/vite.config.js` 中的代理配置：

```javascript
proxy: {
  '/api': {
    target: 'http://localhost:8000',  // 后端地址
    changeOrigin: true,
    secure: false
  }
}
```

这意味着前端请求 `/api/v1/health` 会被代理到 `http://localhost:8000/api/v1/health`

### 5.4 启动前端服务

```bash
# 开发模式启动
npm run dev
```

### 5.5 验证前端服务

启动后，打开浏览器访问：

| 地址 | 说明 |
|------|------|
| http://localhost:5173 | 前端首页 |

---

## 6. 前后端联调验证

### 6.1 确保所有服务都已启动

1. **MySQL 服务** - 确保已启动并能连接
2. **Redis 服务** - 确保已启动并能连接
3. **后端服务** - 运行在 http://localhost:8000
4. **前端服务** - 运行在 http://localhost:5173

### 6.2 测试步骤

#### 步骤 1：测试后端直接访问

打开浏览器访问：
- http://localhost:8000 - 应该显示项目信息
- http://localhost:8000/docs - 应该显示 Swagger 文档
- http://localhost:8000/api/v1/health - 应该返回健康状态 JSON

#### 步骤 2：测试前端访问

打开浏览器访问：
- http://localhost:5173 - 应该显示首页

#### 步骤 3：测试前后端联调

在前端页面（http://localhost:5173）中：

1. **查看状态总览** - 应该显示后端状态、数据库状态、Redis 状态
2. **点击"刷新全部状态"** - 应该重新获取所有状态
3. **点击"测试 Redis 读写"** - 应该测试 Redis 的 set/get/delete 操作
4. **点击"检查后端连接"** - 应该测试后端是否可访问

### 6.3 验证 CORS 跨域

**方式一：使用浏览器开发者工具**

1. 打开前端页面 http://localhost:5173
2. 按 F12 打开开发者工具
3. 切换到 Network（网络）标签
4. 点击页面上的"刷新全部状态"按钮
5. 查看请求的 Response Headers：
   - 应该看到 `Access-Control-Allow-Origin: http://localhost:5173`
   - 状态码应该是 200

**方式二：使用 curl 测试 CORS**

```bash
# 模拟跨域请求
curl -I -X GET http://localhost:8000/api/v1/health \
  -H "Origin: http://localhost:5173" \
  -H "Access-Control-Request-Method: GET"

# 查看响应头中是否包含：
# Access-Control-Allow-Origin: http://localhost:5173
# Access-Control-Allow-Credentials: true
```

### 6.4 预期的成功状态

所有检查都应该显示：

| 检查项 | 预期状态 |
|--------|----------|
| 整体状态 | ✅ 健康 |
| 后端服务 | ✅ healthy |
| 数据库连接 | ✅ 已连接 |
| Redis 连接 | ✅ 已连接 |
| Redis 读写测试 | ✅ success |

---

## 7. 常见问题

### 7.1 数据库连接失败

**问题：** `Can't connect to MySQL server on 'localhost:3306'`

**解决方案：**
1. 检查 MySQL 服务是否启动
   - Windows: 服务管理中查看 MySQL80 服务
   - Mac: `brew services list` 查看 mysql@8.0 状态

2. 检查端口是否被占用
   ```bash
   # Windows
   netstat -ano | findstr :3306
   
   # Mac
   lsof -i :3306
   ```

3. 检查密码是否正确
   - 确认 `backend/.env` 中的 `DATABASE_PASSWORD`

4. 检查数据库是否创建
   ```sql
   CREATE DATABASE learn_platform CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   ```

### 7.2 Redis 连接失败

**问题：** `Connection refused` 或 `Redis connection error`

**解决方案：**
1. 检查 Redis 服务是否启动
   - Windows: 服务管理中查看 Redis 服务
   - Mac: `brew services list` 查看 redis 状态

2. 手动启动 Redis
   ```bash
   # Windows
   redis-server
   
   # Mac
   redis-server
   # 或
   brew services start redis
   ```

3. 检查 Redis 密码
   - 如果 Redis 没有设置密码，`REDIS_PASSWORD` 留空
   - 如果设置了密码，确保配置正确

### 7.3 前后端跨域问题

**问题：** 前端请求后端时出现 CORS 错误

**错误信息：**
```
Access to XMLHttpRequest at 'http://localhost:8000/api/v1/health' from origin 'http://localhost:5173' has been blocked by CORS policy
```

**解决方案：**

**检查后端配置：**
确保 `backend/.env` 中包含前端地址：
```env
BACKEND_CORS_ORIGINS=["http://localhost:5173", "http://127.0.0.1:5173"]
```

**检查后端 CORS 中间件：**
`backend/app/main.py` 中的 CORS 配置：
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=[str(origin) for origin in settings.BACKEND_CORS_ORIGINS],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

**检查前端代理配置：**
`frontend/vite.config.js` 中的代理：
```javascript
proxy: {
  '/api': {
    target: 'http://localhost:8000',
    changeOrigin: true,
    secure: false
  }
}
```

**前端请求应该使用：**
```javascript
// 正确：使用相对路径，走代理
axios.get('/api/v1/health')

// 错误：直接请求后端地址，会触发 CORS
axios.get('http://localhost:8000/api/v1/health')
```

### 7.4 虚拟环境问题

**Windows PowerShell 无法激活虚拟环境：**

**错误：** `在此系统上禁止运行脚本`

**解决方案：**
```powershell
# 以管理员身份运行 PowerShell，执行：
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# 然后重新激活
venv\Scripts\Activate.ps1
```

**或者使用 cmd：**
```cmd
venv\Scripts\activate
```

### 7.5 端口被占用

**问题：** 端口 8000 或 5173 被占用

**解决方案：**

**查看端口占用：**
```bash
# Windows
netstat -ano | findstr :8000
netstat -ano | findstr :5173

# Mac
lsof -i :8000
lsof -i :5173
```

**杀掉占用进程：**
```bash
# Windows（根据 PID）
taskkill /PID <进程ID> /F

# Mac
kill -9 <进程ID>
```

**或者使用其他端口：**

**后端：**
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8080
```

**前端（修改 vite.config.js）：**
```javascript
server: {
  port: 3000,  // 改为其他端口
  ...
}
```

同时需要更新后端的 CORS 配置：
```env
BACKEND_CORS_ORIGINS=["http://localhost:3000"]
```

### 7.6 依赖安装失败

**问题：** pip install 时网络超时

**解决方案：** 使用国内镜像

```bash
# 清华镜像
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple

# 阿里镜像
pip install -r requirements.txt -i https://mirrors.aliyun.com/pypi/simple/

# 永久设置镜像
pip config set global.index-url https://pypi.tuna.tsinghua.edu.cn/simple
```

### 7.7 npm 安装失败

**问题：** npm install 时网络超时

**解决方案：** 使用国内镜像

```bash
# 淘宝镜像
npm config set registry https://registry.npmmirror.com

# 或者使用 cnpm
npm install -g cnpm --registry=https://registry.npmmirror.com
cnpm install
```

---

## 快捷命令汇总

### 后端

```bash
# 进入后端目录
cd backend

# 创建虚拟环境
python -m venv venv

# 激活虚拟环境（Windows）
venv\Scripts\activate

# 激活虚拟环境（Mac）
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple

# 启动服务
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 前端

```bash
# 进入前端目录
cd frontend

# 设置镜像（可选）
npm config set registry https://registry.npmmirror.com

# 安装依赖
npm install

# 启动服务
npm run dev
```

### 访问地址

| 服务 | 地址 |
|------|------|
| 后端首页 | http://localhost:8000 |
| 后端文档 | http://localhost:8000/docs |
| 后端健康检查 | http://localhost:8000/api/v1/health |
| 前端首页 | http://localhost:5173 |

---

## 完成验证清单

- [ ] MySQL 8.0 安装完成并能连接
- [ ] Redis 安装完成并能连接
- [ ] 后端虚拟环境创建完成
- [ ] 后端依赖安装完成
- [ ] 后端服务启动正常（端口 8000）
- [ ] 前端依赖安装完成
- [ ] 前端服务启动正常（端口 5173）
- [ ] 前后端跨域连通成功
- [ ] 数据库连接测试成功
- [ ] Redis 连接测试成功
- [ ] Redis 读写测试成功

如果所有项目都已勾选，恭喜你！前后端分离基础框架搭建完成！
