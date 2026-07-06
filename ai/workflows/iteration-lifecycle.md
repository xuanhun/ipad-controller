# Iteration Lifecycle Workflow

目标：把 MDM 项目从想法推进到可交付 slice，并让需求、计划、实现、测试、复盘互相闭环。

## Slice Definition

一个研发 slice 应满足：

- 目标单一，例如“实现 MDM TokenUpdate 入库”。
- 依赖明确，例如需要 HTTPS、本地证书或 APNs 证书。
- 可测试，例如有协议模拟、单元测试或真机验证。
- 风险明确，例如是否涉及 Supervised、高危命令或隐私数据。

## Flow

1. Intake：从需求文档或用户请求提取目标，确认是否需要新 spec，更新 [../state/iteration-board.md](../state/iteration-board.md)。
2. Plan：在 `docs/superpowers/plans/YYYY-MM-DD-xxx.md` 写计划，使用 checkbox 跟踪状态，写明验证方式。
3. Implement：按计划小步修改，保持 MDM 协议、安全、审计边界清晰。
4. Verify：执行相关测试，报告写入 `test-reports/`，更新计划中的验收结果。
5. Review：检查需求是否满足，检查风险是否仍然存在，更新 execution log 或 iteration board。

## Plan Template

```md
# YYYY-MM-DD Plan Name

## Goal

## Scope

## Tasks

- [ ] Task 1
- [ ] Task 2
- [ ] Verification

## Validation

## Risks

## Handoff
```

## Done Criteria

- 需求或计划对应的验收标准已满足。
- 测试或人工验证有记录。
- 高危能力有审计、安全和回滚说明。
- `python3 scripts/validate_wisdom_system.py` 通过。
