# Execution Log Protocol

目标：让长任务、调研、排障和跨会话研发能可靠恢复，不靠聊天上下文记忆。

## Where To Write

- 当前入口状态：`ai/state/live-execution-board.md`
- 迭代总览：`ai/state/iteration-board.md`
- 长日志：`ai/state/execution-logs/YYYY-MM-DD-topic.md`
- 测试证据：`test-reports/...`
- 稳定结论：`docs/superpowers/specs/...`

## Live Board Rules

- 保持短小，只写当前目标、活动文件、最近验证、下一步。
- 不写长篇分析。
- 指向具体计划、日志或报告。

## Execution Log Template

```md
# YYYY-MM-DD Topic

## Goal

## Context

## Timeline

## Decisions

## Evidence

## Blockers

## Next Steps
```

## When To Update

- 开始超过一个文件的研发 slice。
- 做 MDM 官方能力调研。
- 遇到证书、APNs、Profile、设备注册、真机验证问题。
- 跑完测试并产生重要失败或结论。
- 准备把任务交给下一轮 AI/开发者继续。
