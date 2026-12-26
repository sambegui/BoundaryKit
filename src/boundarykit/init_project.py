"""Scaffold a project directory for adopting BoundaryKit."""

from __future__ import annotations

from pathlib import Path

from .packet import scaffold

PRECOMMIT = """repos:
  - repo: https://github.com/sambegui/BoundaryKit
    rev: v1.6.0
    hooks:
      - id: boundarykit-check
"""


def init(root: Path, packet: str | None = None) -> list[str]:
    messages: list[str] = []
    root.mkdir(parents=True, exist_ok=True)
    packets = root / "packets"
    if packets.exists():
        messages.append(f"exists  {packets}")
    else:
        packets.mkdir(parents=True)
        messages.append(f"created {packets}")
    pre = root / ".pre-commit-config.yaml"
    if pre.exists():
        messages.append(f"exists  {pre} (left unchanged)")
    else:
        pre.write_text(PRECOMMIT, encoding="utf-8")
        messages.append(f"wrote   {pre}")
    if packet:
        target = packets / f"{packet}.md"
        if target.exists():
            messages.append(f"exists  {target} (left unchanged)")
        else:
            target.write_text(scaffold(packet), encoding="utf-8")
            messages.append(f"wrote   {target}")
    return messages
