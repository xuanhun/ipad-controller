# Repository Map

当前仓库处于文档和治理体系初始化阶段。

## Current Directories

- `AGENTS.md`: AI 与研发入口。
- `README.md`: 项目说明和智慧体系入口。
- `docs/requirements.md`: MDM 产品需求主文档。
- `docs/superpowers/specs/`: 稳定设计规格、架构决策、能力边界说明。
- `docs/superpowers/plans/`: 研发计划和迭代 checklist。
- `ai/`: 研发治理层。
- `ai/workflows/`: 需求、测试、迭代、日志、工具流程。
- `ai/references/`: MDM、隐私、安全和贡献规范。
- `ai/state/`: 当前状态、迭代看板、执行日志。
- `test-reports/`: 验证证据。
- `scripts/`: 本地治理和质量脚本。

## Future Code Placement

- `server/` or `packages/server/`: API、MDM Server、命令队列、Profile 生成。
- `web/` or `packages/admin-web/`: 家长控制台。
- `ipad-app/` or `apps/child-ipad/`: 可选孩子端 App。
- `tests/`: 与 runtime 代码直接相关的自动化测试。

## Boundary

- `ai/` 不被 runtime import。
- `docs/` 和 `test-reports/` 不参与生产运行。
- 真实证书、私钥、设备 token、家庭数据不能进入仓库。
