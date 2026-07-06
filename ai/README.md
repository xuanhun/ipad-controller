# AI Wisdom System

`ai/` 是 ipad-controller 的研发治理层，负责把产品方向、MDM 边界、需求变更、测试证据、迭代状态和研发规范组织成可持续维护的体系。

## Core Boundary

- `ai/` governs.
- `docs/` records stable product and engineering decisions.
- Runtime code executes product behavior and must not depend on `ai/`.
- Test reports, investigations, execution logs, iteration boards, quality gates, and process knowledge live outside runtime modules.

## Entry Points

- Workflow routing: [indexes/workflows.md](indexes/workflows.md)
- Reference routing: [indexes/references.md](indexes/references.md)
- Live state router: [state/live-execution-board.md](state/live-execution-board.md)
- Iteration board: [state/iteration-board.md](state/iteration-board.md)
- Execution logs: [state/execution-logs](state/execution-logs)

## Governance Scope

- 需求治理：从用户意图、Apple MDM 能力边界、验收标准和风险取舍出发维护需求。
- 测试治理：为 MDM 协议、Profile、APNs、控制台、审计、安全和隐私建立分层验证。
- 迭代治理：把大目标切成可验收 slice，记录计划、执行、证据和复盘。
- 日志治理：把长任务状态写入 live board 和 execution logs，避免上下文丢失。
- 工具治理：维护本地脚本、校验命令、测试报告位置和工程准入规则。
- 规范治理：维护 MDM、证书、隐私、安全、文档和代码风格边界。

## Default Flow

1. 需求变化先进入 [workflows/requirements-governance.md](workflows/requirements-governance.md)。
2. 研发任务进入 [workflows/iteration-lifecycle.md](workflows/iteration-lifecycle.md)。
3. 测试和验收进入 [workflows/testing-system.md](workflows/testing-system.md)。
4. 长任务按 [workflows/execution-log-protocol.md](workflows/execution-log-protocol.md) 留痕。
5. 发布或合并前按 [workflows/tooling-and-release-gates.md](workflows/tooling-and-release-gates.md) 检查。
