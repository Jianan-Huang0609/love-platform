# Love Platform — Grill Me Decision Record

> 日期：2026-05-06 | 方法：grill-me 决策树消解

## 项目定位

**类型：** Personal Path — 无外部 stakeholder，自己决定所有方向。

**核心目标：** 一个两个人用的小平台，把恋爱中的互动（聊天、约会、目标、纪念日）从散落的聊天记录和记忆变成一个结构化的、可回溯的私有空间。

## 决策矩阵

| 维度 | 决策 | 理由 |
|------|------|------|
| 使用场景 | 混合——各自手机用 + 一起互动 | 分开记录各自内容，约会/吵架时一起使用 |
| 身份系统 | 4 位 PIN 码 | 无需注册，两个人知道对方 PIN 就行 |
| 数据隔离 | 输入隔离，输出共享 | 各自写的只有自己能改，但两个人看到的输出是一样的 |
| 后端 | SQLite + FastAPI | 先轻后重。Mac mini 上跑，两个人用，SQLite 足够 |
| 前端 | React/Vite → Vercel | 组件化好管理，push 自动部署 |
| Love Spinner | 直接嵌现有页面 | HJN-Bot/Love-Spinner 已部署，先嵌后改风格 |

## 模块决策

### 1. Love Spinner（P0）
- **来源：** 复用 HJN-Bot/Love-Spinner（88 题双人转盘）
- **方式：** 先嵌现有页面，后续改风格和交互
- **状态：** 已有部署 → 直接嵌入

### 2. 人生方向指标（P1）
- **内容：** 个人目标 + 共同目标，从日常对话动态生长
- **示例：** 早安晚安电话、拍照学习、Love Highlights、翻墙/信源拓展、KK 时间
- **设定：** 各自设自己的，自己 mark 进度。共同目标一起 check
- **来源：** 0505 ✨闪耀纲要（一次会议产出）

### 3. 开会记录（P2）
- **方式：** 会后手动输入纪要，平台存档
- **不需要：** 自动抓取聊天、AI 提取——保持轻量
- **痛点：** 现在开会记在脑子里/聊天记录里，过几天就忘了

### 4. 约会记录（P3）
- **内容：** 时间 + 地点 + 一句话 + 照片
- **功能：** 分类（吃饭/逛公园/旅行/宅家）、评分（1-5⭐）、照片墙
- **不需要：** 花费统计、地图

### 5. 综艺任务（P4）
- **核心：** 预存规则库 + Agent 动态下发秘密任务
- **玩法：** 系统给两人各发秘密任务（「用左手牵对方」、「说一句反话逗笑」），先被发现算输
- **类似：** Agent chatbox——规则预存，任务每次动态生成

### 6. 纪念日（P5）
- **内容：** 纪念日列表 + 倒计时天数
- **功能：** 每个纪念日关联照片/一句话，到时弹出回忆

### 7. 猫猫判官（P6）
- **功能：** 各自写各自的观点，系统存档
- **角色：** 中立记录员——不做判定，不分析，不幽默
- **目的：** 吵架时逼双方冷静写清楚，不是让 AI 判谁对谁错

## 技术细节

### 数据模型（初版）

```
users
  id, pin, name, created_at

goals
  id, user_id, title, type(personal|shared), progress(0-100), created_at, updated_at

meeting_notes
  id, title, content, created_by, created_at

dates
  id, title, location, category, rating(1-5), note, photo_url, created_at

challenges
  id, rule_set, task_description, assigned_to, status(pending|done|caught), created_at

anniversaries
  id, title, date, photo_url, note, created_at

judge_sessions
  id, person_a_statement, person_b_statement, created_at
```

### API 路由（初版）

```
GET    /api/health
POST   /api/auth          { pin } → { token }
GET    /api/goals          ?user_id=
POST   /api/goals          { title, type, progress }
PATCH  /api/goals/:id      { progress }
GET    /api/meeting-notes
POST   /api/meeting-notes  { title, content }
GET    /api/dates
POST   /api/dates          { title, location, category, rating, note }
GET    /api/anniversaries
POST   /api/anniversaries  { title, date, photo_url, note }
GET    /api/challenges     ?status=
POST   /api/challenges     { task_description, assigned_to }
PATCH  /api/challenges/:id { status }
GET    /api/judge-sessions
POST   /api/judge-sessions { person_a_statement, person_b_statement }
```

## 下一步

1. 搭项目骨架（backend + frontend）
2. 嵌入 Love Spinner
3. 实现人生方向指标模块
4. 按优先级逐个推进
