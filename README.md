# ipad-controller
ipad 控制程序，能够远程控制家里的ipad，提供丰富的学习挑战，控制孩子沉迷，提升学习兴趣

## 项目智慧体系入口

本项目参考 `visactor-skills` 的智慧系统模式，使用 `ai/` 作为研发治理层，负责需求、测试、迭代、日志、工具和规范的统一管控。

- AI/研发入口：[AGENTS.md](AGENTS.md)
- 智慧体系说明：[ai/README.md](ai/README.md)
- 需求文档：[docs/requirements.md](docs/requirements.md)
- 稳定规格：[docs/superpowers/specs](docs/superpowers/specs)
- 迭代计划：[docs/superpowers/plans](docs/superpowers/plans)
- 测试报告：[test-reports](test-reports)

默认研发顺序：

1. 先读 `AGENTS.md`。
2. 再读 `docs/requirements.md` 和相关 `ai/workflows/`。
3. 修改需求、计划、测试或代码前，更新对应治理文档。
4. 完成后运行 `python3 scripts/validate_wisdom_system.py` 做结构校验。
