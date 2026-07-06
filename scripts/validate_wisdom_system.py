#!/usr/bin/env python3
"""Validate the lightweight project wisdom-system structure."""

from __future__ import annotations

from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "AGENTS.md",
    "ai/README.md",
    "ai/indexes/workflows.md",
    "ai/indexes/references.md",
    "ai/workflows/requirements-governance.md",
    "ai/workflows/testing-system.md",
    "ai/workflows/iteration-lifecycle.md",
    "ai/workflows/execution-log-protocol.md",
    "ai/workflows/tooling-and-release-gates.md",
    "ai/references/repository-map.md",
    "ai/references/repo-contribution-guide.md",
    "ai/references/apple-mdm-boundary.md",
    "ai/references/mdm-development-standards.md",
    "ai/references/security-privacy-baseline.md",
    "ai/state/README.md",
    "ai/state/live-execution-board.md",
    "ai/state/iteration-board.md",
    "ai/state/execution-logs/README.md",
    "docs/requirements.md",
    "docs/superpowers/specs/README.md",
    "docs/superpowers/plans/README.md",
    "test-reports/README.md",
]

FORBIDDEN_SECRET_MARKERS = [
    "BEGIN" + " PRIVATE KEY",
    "BEGIN" + " RSA PRIVATE KEY",
    "BEGIN" + " EC PRIVATE KEY",
    "push" + "_magic:",
    "unlock" + "_token:",
]


def main() -> int:
    missing = [path for path in REQUIRED_FILES if not (ROOT / path).is_file()]
    if missing:
        print("Missing required wisdom-system files:")
        for path in missing:
            print(f"  - {path}")
        return 1

    scanned_roots = ["AGENTS.md", "ai", "docs", "test-reports", "scripts"]
    violations: list[str] = []
    for root in scanned_roots:
        base = ROOT / root
        paths = [base] if base.is_file() else base.rglob("*")
        for path in paths:
            if not path.is_file():
                continue
            if path.suffix not in {".md", ".py", ".json", ".txt"}:
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            for marker in FORBIDDEN_SECRET_MARKERS:
                if marker in text:
                    violations.append(f"{path.relative_to(ROOT)} contains forbidden marker {marker!r}")

    if violations:
        print("Wisdom-system validation failed:")
        for violation in violations:
            print(f"  - {violation}")
        return 1

    print("Wisdom-system validation passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
