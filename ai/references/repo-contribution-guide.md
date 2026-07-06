# Repository Contribution Guide

## Development Rules

- Search with `rg`.
- Keep changes scoped to the active requirement or plan.
- Do not revert unrelated dirty worktree changes.
- Markdown should be concise, task-oriented, and easy to scan.
- JSON uses 2-space indentation, double quotes, and no trailing commas.
- Prefer structured parsers/serializers for plist, JSON, and mobileconfig payloads.

## MDM-Specific Rules

- Do not claim capability unless it maps to an Apple MDM command, Profile payload, Supervised restriction, APNs wakeup, or child App behavior.
- Any Supervised-only feature must state the prerequisite in product docs and UI copy.
- Any command touching lock, wipe, passcode, lost mode, app install/remove, profile install/remove, or certificate rotation requires audit logging.
- Never log private keys, APNs tokens, device identity certificates, push magic, unlock token, child personal data, or raw profile secrets.

## Documentation Rules

- Product behavior: update `docs/requirements.md`.
- Stable design: add or update `docs/superpowers/specs/YYYY-MM-DD-topic.md`.
- Multi-step implementation: add or update `docs/superpowers/plans/YYYY-MM-DD-topic.md`.
- Long execution state: update `ai/state/live-execution-board.md` and a linked execution log.
- Test evidence: write to `test-reports/`.

## Validation Defaults

- Governance changes: `python3 scripts/validate_wisdom_system.py`.
- Runtime code gates will be added once the server/web/app code exists.

## Review And Commit

- Keep commits focused.
- PR summaries should cover changes, impact, validation, and residual risk.
- Do not commit generated transient reports unless they are deliberate verification evidence.
