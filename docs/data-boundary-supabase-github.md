# Supabase 与 GitHub 私有仓库的数据边界

日期：2026-06-29

## 核心原则

Supabase 做 App 运行时后端，GitHub 私有仓库做长期 Markdown 归档和 Agent 可读的 source of truth。

不要让手机网页前端直接持有 GitHub token。

## 为什么不让前端直接写 GitHub

前端直接写 GitHub 私有仓库的问题：

- token 很难安全保存
- 权限范围可能过大
- 手机浏览器会话容易残留
- 调试和出错时风险高
- 后续如果两个人都用，权限边界会变复杂

如果要写 GitHub，应该通过可信后端或手动脚本完成，而不是 React 前端直接写。

## Supabase 负责什么

Supabase 负责运行时数据：

- 用户身份
- 登录状态
- 记录元数据
- 问答答案
- 记忆卡片
- 三支柱关联
- 协议状态
- 导出队列
- 轻量索引

Supabase 也适合：

- Row Level Security
- 手机端 API
- 双人实时互动
- 未来照片/附件元数据

## GitHub 私有仓库负责什么

GitHub 负责长期、可审计、Agent 可读的 Markdown：

- 月度关系复盘
- 季度三支柱复盘
- 已生效协议
- 重要记忆合集
- 冲突修复结论
- 产品设计和开发文档

GitHub 不应该是 App 唯一运行时数据库。它更适合作为归档层、审计层和 Agent 维护层。

## 推荐数据流

### 1. 捕捉

手机 Web App 写入 Supabase。

### 2. 复盘

两个人把记录标记为重要、已解决、已确认、待导出。

### 3. 导出

后端脚本或 Agent 把被选中的记录转成 Markdown，并提交到 GitHub 私有仓库。

### 4. Agent 使用

Agent 后续读取 GitHub Markdown 作为长期上下文，不需要直接接触 Supabase 原始库。

## P1 最小表结构

### users

- id
- display_name
- role
- auth_provider
- created_at

### records

- id
- type
- title
- summary
- body
- created_by
- visibility_state
- linked_pillar
- status
- created_at
- updated_at

### qa_sessions

- id
- prompt
- mode
- reveal_state
- linked_pillar
- created_at

### qa_answers

- id
- session_id
- user_id
- answer
- submitted_at

### agreements

- id
- title
- statement
- source_record_id
- status
- accepted_by_a
- accepted_by_b
- effective_at
- review_at

### exports

- id
- export_type
- source_ids
- target_path
- status
- commit_sha
- created_at
- completed_at

## Markdown 导出路径建议

```text
records/YYYY/MM/YYYY-MM-DD-title.md
reviews/monthly/YYYY-MM-relationship-review.md
reviews/quarterly/YYYY-QN-three-pillars.md
agreements/active/title.md
agreements/archive/title.md
memories/highlights/YYYY-MM.md
```

每个导出文件包含：

- 日期
- 类型
- 参与者
- 简短摘要
- 结构化字段
- 决定
- 下次复盘时间
- 来源 record id

## 隐私边界

不要默认导出这些内容：

- 原始冲突陈述
- 敏感家庭/财务假设
- 未对齐的长回答
- 私人草稿

导出的是共同确认后的结论，不是所有原始输入。

## P1 建议

先做手动导出：

1. 记录存 Supabase
2. 增加 `export_ready` 状态
3. 手动运行后端脚本或 Agent 导出
4. commit Markdown 到 GitHub

等真实使用稳定后，再做定时导出。

