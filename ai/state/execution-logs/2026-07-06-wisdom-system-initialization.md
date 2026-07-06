# 2026-07-06 Wisdom System Initialization

## Goal

参考 `/Users/bytedance/Documents/code/visactor-skills` 的智慧系统，为 ipad-controller 建立研发管控体系，覆盖需求、测试、迭代、日志、工具和规范。

## Context

当前项目以家庭 iPad MDM 控制程序为产品方向，已有 MDM 专版需求文档 `docs/requirements.md`。仓库尚无 runtime 代码，因此本轮只建立治理层和文档体系。

## Decisions

- 使用 `AGENTS.md` 作为 AI/研发入口。
- 使用 `ai/` 作为治理层，承载 workflows、references、state。
- 使用 `docs/superpowers/specs/` 放稳定规格。
- 使用 `docs/superpowers/plans/` 放实施计划。
- 使用 `test-reports/` 放验证证据。
- 使用 `scripts/validate_wisdom_system.py` 做治理结构校验。

## Created Areas

- 需求治理：`ai/workflows/requirements-governance.md`
- 测试治理：`ai/workflows/testing-system.md`
- 迭代治理：`ai/workflows/iteration-lifecycle.md`
- 日志治理：`ai/workflows/execution-log-protocol.md`
- 工具和发布门禁：`ai/workflows/tooling-and-release-gates.md`
- MDM 边界、开发规范、安全隐私基线：`ai/references/`

## Evidence

`python3 scripts/validate_wisdom_system.py` passed.

## Next Steps

- 开始 MDM enrollment 原型前，先创建 `docs/superpowers/plans/YYYY-MM-DD-mdm-enrollment-prototype.md`。
- runtime 代码落地后，补充实际 build/test/lint 命令到 `ai/workflows/tooling-and-release-gates.md` 和 `ai/references/repo-contribution-guide.md`。
