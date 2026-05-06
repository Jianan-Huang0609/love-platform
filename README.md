# Love Platform

两个人的私有平台——话题转盘、目标管理、会议记录、约会记忆、综艺任务、纪念日倒计时。

## 技术栈

| 层 | 选型 | 部署 |
|---|------|------|
| 前端 | React + Vite + TypeScript | Vercel（push 即部署） |
| 后端 | FastAPI + SQLite | Mac mini（本地） |
| 身份 | 4 位 PIN 码 | 输入隔离，输出共享 |

## 模块（按优先级）

| # | 模块 | 状态 | 描述 |
|---|------|------|------|
| 1 | **Love Spinner** | 🔜 嵌现有页面 | 双人盲选题 → 协商答案 |
| 2 | **人生方向指标** | 🔜 | 混合目标（个人+共同），从对话动态生长 |
| 3 | **开会记录** | 🔜 | 会后手动记录，平台存档 |
| 4 | **约会记录** | 🔜 | 时间/地点/照片 + 分类评分 + 照片墙 |
| 5 | **综艺任务** | 🔜 | 预存规则库 + 动态下发秘密任务 |
| 6 | **纪念日** | 🔜 | 列表 + 倒计时 + 照片回忆弹出 |
| 7 | **猫猫判官** | 🔜 | 中立法官：各自写，系统存档，不做判定 |

## 目录结构

```
love-platform/
├── README.md              ← 本文件
├── docs/
│   └── grill-decisions.md ← Grill Me 决策记录
├── backend/
│   ├── main.py            ← FastAPI 入口
│   ├── models.py          ← SQLite 数据模型
│   ├── database.py        ← 数据库连接
│   └── requirements.txt   ← Python 依赖
├── frontend/
│   ├── src/               ← React 组件
│   ├── public/            ← 静态资源（Love Spinner 嵌入）
│   └── package.json       ← Node 依赖
└── .gitignore
```

## 启动

```bash
# 后端
cd backend && pip install -r requirements.txt && uvicorn main:app --reload

# 前端
cd frontend && npm install && npm run dev
```

## 相关仓库

- [Love Spinner](https://github.com/HJN-Bot/Love-Spinner) — 话题转盘（已部署 GitHub Pages）
- [engineering-retrospectives](https://github.com/Jianan-Huang0609/engineering-retrospectives) — 项目复盘模板
