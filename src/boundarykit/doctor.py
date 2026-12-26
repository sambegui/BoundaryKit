"""Readiness checks for a machine adopting BoundaryKit.

`boundarykit doctor` reports whether the local environment can run the CLI and
whether the packets it can find in a directory pass the structural check. It
looks only at the local filesystem and PATH; it runs no probes and makes no
network calls.
"""

from __future__ import annotations

import platform
import shutil
import sys
from dataclasses import dataclass
from pathlib import Path

from . import __version__
from .packet import check

MIN_PYTHON = (3, 11)


@dataclass
class Check:
    level: str
    name: str
    detail: str = ""


def _in_git_repo(start: Path) -> bool:
    p = start if start.is_dir() else start.parent
    for q in (p, *p.parents):
        if (q / ".git").exists():
            return True
    return False


def _find_packets(target: Path) -> list[Path]:
    if target.is_file():
        return [target]
    out: list[Path] = []
    for name in ("packets", "packet"):
        d = target / name
        if d.is_dir():
            out.extend(sorted(d.rglob("*.md")))
    return out


def run(target: str | None = None) -> list[Check]:
    checks: list[Check] = []
    ver = platform.python_version()
    if sys.version_info >= MIN_PYTHON:
        checks.append(Check("ok", "python", ver))
    else:
        checks.append(
            Check("fail", "python", f"{ver} (needs >= {MIN_PYTHON[0]}.{MIN_PYTHON[1]})")
        )
    checks.append(Check("ok", "boundarykit", __version__))

    git = shutil.which("git")
    checks.append(Check("ok" if git else "warn", "git", git or "not found on PATH"))
    pre = shutil.which("pre-commit")
    checks.append(
        Check(
            "ok" if pre else "warn",
            "pre-commit",
            pre or "not on PATH (optional; see docs/ci.md)",
        )
    )

    root = Path(target).expanduser() if target else Path.cwd()
    if root.is_file():
        repo_root = root.parent
    else:
        repo_root = root
    is_repo = _in_git_repo(repo_root)
    checks.append(
        Check(
            "info",
            "directory",
            f"{repo_root}" + (" (git repository)" if is_repo else " (not a git repository)"),
        )
    )

    packets = _find_packets(root)
    if not packets:
        checks.append(
            Check(
                "info",
                "packets",
                "none found (create one with: boundarykit new <workload>)",
            )
        )
        return checks

    for packet in packets:
        try:
            text = packet.read_text(encoding="utf-8")
        except OSError as exc:
            checks.append(Check("fail", "packet", f"{packet}: cannot read: {exc}"))
            continue
        problems, summary = check(text)
        if problems:
            checks.append(
                Check("fail", "packet", f"{packet}: {len(problems)} problem(s)")
            )
        else:
            checks.append(
                Check(
                    "ok",
                    "packet",
                    f"{packet} ({len(summary.crossings)} crossings, {len(summary.probes)} probes)",
                )
            )
    return checks
