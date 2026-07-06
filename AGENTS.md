# iPad Controller AI Entry

这是本仓库的 AI 与研发协作入口。进入项目后，先按本文件选择上下文，再进行需求、测试、迭代或代码实现。

## First Read Order

1. Read this file.
2. Read the product requirement: [docs/requirements.md](docs/requirements.md).
3. Pick the relevant workflow from [ai/indexes/workflows.md](ai/indexes/workflows.md).
4. When continuing long-running work, read [ai/state/live-execution-board.md](ai/state/live-execution-board.md).
5. Open only the linked specs, plans, logs, references, or reports needed for the newest request.

## Wisdom System

- [ai/](ai) is the governance layer: requirements, workflows, quality gates, iteration state, logs, and development standards.
- [docs/](docs) is the stable product and engineering documentation layer.
- Future runtime code should live outside `ai/`; runtime code must not depend on `ai/` files.
- Test reports, investigation notes, quality evidence, execution logs, and iteration boards belong in `ai/`, `docs/superpowers/`, or `test-reports/`, not mixed into runtime modules.

## Directory Map

- [ai/workflows](ai/workflows): requirement, testing, iteration, logging, and release workflows.
- [ai/references](ai/references): repository map, MDM boundaries, security baseline, contribution rules.
- [ai/state](ai/state): live execution board, iteration board, and execution logs.
- [docs/requirements.md](docs/requirements.md): current MDM product requirements.
- [docs/superpowers/specs](docs/superpowers/specs): stable design specs and decisions.
- [docs/superpowers/plans](docs/superpowers/plans): implementation plans and iteration checklists.
- [test-reports](test-reports): manual and automated verification evidence.
- [scripts](scripts): local governance and quality scripts.

## Default Operating Rules

- Preserve this priority order: product boundary > MDM protocol correctness > security/privacy > verification evidence > implementation speed.
- MDM work must respect Apple official protocol boundaries; do not design around jailbreak, private APIs, hidden monitoring, or remote desktop claims.
- Any behavior that touches enrollment, APNs, profiles, certificates, commands, device identity, or erasure must include security and audit considerations.
- Requirement changes should update `docs/requirements.md` or a dated spec under `docs/superpowers/specs/`.
- Implementation slices should have a plan under `docs/superpowers/plans/` when they span more than one file or affect architecture.
- Testing work should leave evidence in `test-reports/` and update the relevant workflow or state board.
- Leave unrelated dirty worktree changes alone.

## Validation

Run the governance structure gate after changing `ai/`, `docs/superpowers/`, `test-reports/`, or `scripts/`:

```bash
python3 scripts/validate_wisdom_system.py
```

When runtime code exists, add targeted build/test commands to [ai/references/repo-contribution-guide.md](ai/references/repo-contribution-guide.md).

## Recovery Checklist

When context was compacted or a new AI conversation resumes:

1. Read [ai/state/live-execution-board.md](ai/state/live-execution-board.md).
2. Run `git status --short --branch`.
3. Read the active plan or log linked from the live board.
4. Continue the newest user request; do not resume historical work unless asked.
