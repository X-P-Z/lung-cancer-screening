# 居民肺癌早筛自助评估系统

基于多维度风险因子的肺癌风险评估 Web 应用，采用 Vue 3 + FastAPI + MySQL 全栈架构。

## 功能特性

- **用户系统**：注册、登录、JWT 认证、角色区分（普通用户/管理员）
- **风险评估**：基于 7 大风险因子（年龄、吸烟状态、包年数、二手烟、家族史、慢性肺病、职业暴露）进行科学评估
- **规则引擎**：加权评分算法，自动计算风险等级（低/中/高）
- **数据可视化**：ECharts 雷达图展示各因子得分，趋势图展示历史变化
- **评估历史**：查看历次评估记录和详情
- **管理后台**：数据概览、用户管理、评估记录管理

## 技术栈

| 层 | 技术 |
|---|------|
| 前端 | Vue 3 + TypeScript + Element Plus + ECharts |
| 后端 | Python FastAPI + SQLAlchemy |
| 数据库 | MySQL |
| 认证 | JWT (python-jose + bcrypt) |

## 项目结构

```
lung-cancer-screening/
├── backend/                    # 后端
│   ├── app/
│   │   ├── main.py            # FastAPI 入口
│   │   ├── config.py          # 配置
│   │   ├── database.py        # 数据库连接
│   │   ├── models/            # 数据模型
│   │   ├── schemas/           # Pydantic 模型
│   │   ├── routers/           # API 路由
│   │   ├── services/          # 业务逻辑
│   │   └── utils/             # 工具函数
│   └── requirements.txt
├── frontend/                   # 前端
│   ├── src/
│   │   ├── api/               # API 调用
│   │   ├── components/        # 组件
│   │   ├── views/             # 页面
│   │   ├── router/            # 路由
│   │   └── stores/            # 状态管理
│   └── package.json
└── README.md
```

## 快速开始

### 1. 环境准备

- Python 3.10+
- Node.js 18+
- MySQL 8.0+

### 2. 数据库配置

```sql
CREATE DATABASE lung_screening CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 3. 后端启动

```bash
cd backend

# 创建虚拟环境
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt

# 创建 .env 文件（可选，修改数据库配置）
# DB_HOST=localhost
# DB_PORT=3306
# DB_USER=root
# DB_PASSWORD=your_password
# DB_NAME=lung_screening
# SECRET_KEY=your-secret-key

# 启动服务
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

启动后访问 http://localhost:8000/docs 查看 API 文档。

### 4. 前端启动

```bash
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

启动后访问 http://localhost:5173 查看前端页面。

### 5. 创建管理员账号

注册一个普通用户后，在数据库中将该用户的 `role` 字段修改为 `admin`：

```sql
UPDATE users SET role = 'admin' WHERE username = 'your_username';
```

## API 接口

| 方法 | 路径 | 说明 | 认证 |
|------|------|------|------|
| POST | /api/auth/register | 用户注册 | 否 |
| POST | /api/auth/login | 用户登录 | 否 |
| GET | /api/auth/me | 获取当前用户 | 是 |
| POST | /api/assessment/submit | 提交评估 | 是 |
| GET | /api/assessment/history | 评估历史 | 是 |
| GET | /api/assessment/{id} | 评估详情 | 是 |
| GET | /api/admin/stats | 系统统计 | 管理员 |
| GET | /api/admin/users | 用户列表 | 管理员 |
| GET | /api/admin/assessments | 评估记录 | 管理员 |
| DELETE | /api/admin/users/{id} | 删除用户 | 管理员 |

## 评估规则

基于《中国肺癌筛查与早诊早治指南》，采用加权评分法：

| 因子 | 分值范围 |
|------|---------|
| 年龄 | 0-5 分 |
| 吸烟状态 | 0-4 分 |
| 吸烟包年数 | 0-5 分 |
| 二手烟暴露 | 0-2 分 |
| 肺癌家族史 | 0-4 分 |
| 慢性肺病史 | 0-3 分 |
| 职业暴露 | 0-3 分 |

**风险等级划分**：
- 🟢 低风险（0-5分）：常规体检即可
- 🟡 中风险（6-12分）：建议每年 LDCT 筛查
- 🔴 高风险（13-26分）：强烈建议尽快 LDCT 筛查

## 免责声明

本系统仅供健康风险自评参考，评估结果不构成医学诊断或医疗建议。如有健康疑虑，请及时前往正规医疗机构就诊。
