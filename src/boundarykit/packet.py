"""Structural checks and scaffolding for BoundaryKit adoption packets.

The checks here are deliberately structural. They confirm that a packet has the
five named outputs, a shared record identity, consistent record IDs, and
traceable crossing/probe references, and that a design-level packet marks its
unexecuted checks NOT RUN. They do not evaluate whether any evidence is real.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

SECTION_SPECS: tuple[tuple[str, str], ...] = (
    ("Boundary record", "BR"),
    ("Capability contract", "CC"),
    ("Placement decision", "PD"),
    ("Desired-state record", "DS"),
    ("Recovery rehearsal record", "RR"),
)

_IDENTITY_FIELDS = ("workload", "revision", "date", "evidence level", "risk tier")

EVIDENCE_LEVEL_KEYWORDS = ("design", "example", "fictional")

_HEADING = re.compile(
    r"^#{1,6}\s+(?:\d+\.\s+)?"
    r"(Boundary record|Capability contract|Placement decision|"
    r"Desired-state record|Recovery rehearsal record)\b(.*)$",
    re.IGNORECASE,
)

_CROSSING_ID = re.compile(r"^C\d+$")
_PROBE_ID = re.compile(r"^P\d+$")
_ANY_CROSSING = re.compile(r"\b(C\d+)\b")


def _cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


@dataclass
class PacketSummary:
    sections: dict[str, str] = field(default_factory=dict)
    record_ids: list[str] = field(default_factory=list)
    crossings: list[str] = field(default_factory=list)
    probes: list[str] = field(default_factory=list)
    evidence_level: str | None = None


def summarize(text: str) -> PacketSummary:
    summary = PacketSummary()
    for line in text.splitlines():
        m = _HEADING.match(line)
        if not m:
            continue
        name = next(n for n, _ in SECTION_SPECS if n.lower() == m.group(1).lower())
        fid = re.search(r"`([^`]+)`", m.group(2))
        value = fid.group(1).strip() if fid else ""
        summary.sections.setdefault(name, value)
        if value:
            summary.record_ids.append(value)
        continue
    for line in text.splitlines():
        if not line.lstrip().startswith("|"):
            continue
        cells = _cells(line)
        if not cells:
            continue
        if _CROSSING_ID.match(cells[0]):
            cid = cells[0]
            if cid not in summary.crossings:
                summary.crossings.append(cid)
        elif _PROBE_ID.match(cells[0]):
            pid = cells[0]
            if pid not in summary.probes:
                summary.probes.append(pid)
    m = re.search(r"evidence level[^`\n]*`([^`]+)`", text, re.IGNORECASE)
    if m:
        summary.evidence_level = m.group(1).strip()
    return summary


def check(text: str) -> tuple[list[str], PacketSummary]:
    """Return (problems, summary). An empty problem list means structurally valid."""
    problems: list[str] = []
    summary = summarize(text)

    for name, prefix in SECTION_SPECS:
        if name not in summary.sections:
            problems.append(f"missing section: {name}")
            continue
        rid = summary.sections[name]
        if not rid:
            problems.append(f"missing record id on section: {name}")
        elif not rid.startswith(prefix + "-"):
            problems.append(
                f"{name} record id '{rid}' should start with '{prefix}-'"
            )

    suffixes = {
        rid.split("-", 1)[1]
        for rid in summary.record_ids
        if "-" in rid
    }
    if len(suffixes) > 1:
        problems.append(
            "record ids do not share a workload/revision suffix: "
            + ", ".join(sorted(suffixes))
        )

    lowered = text.lower()
    for word in _IDENTITY_FIELDS:
        if word not in lowered:
            problems.append(f"missing shared record identity field: {word}")

    if not summary.crossings:
        problems.append("no crossings (C# rows) found")
    if not summary.probes:
        problems.append("no probes (P# rows) found")

    referenced: set[str] = set()
    for line in text.splitlines():
        if not line.lstrip().startswith("|"):
            continue
        cells = _cells(line)
        if len(cells) < 2 or not _PROBE_ID.match(cells[0]):
            continue
        ids = _ANY_CROSSING.findall("|".join(cells[1:]))
        if not ids:
            problems.append(f"probe {cells[0]} does not reference a crossing")
        for cid in ids:
            referenced.add(cid)
            if cid not in summary.crossings:
                problems.append(f"probe {cells[0]} references unknown crossing {cid}")
    for cid in summary.crossings:
        if cid not in referenced:
            problems.append(f"crossing {cid} has no probe")

    if summary.evidence_level:
        level = summary.evidence_level.lower()
        design_only = any(k in level for k in EVIDENCE_LEVEL_KEYWORDS)
        if design_only and "NOT RUN" not in text:
            problems.append(
                "design-level evidence level must mark unexecuted checks NOT RUN"
            )

    return problems, summary


def scaffold(
    workload: str,
    *,
    revision: str = "TBD",
    owner: str = "TBD",
    date: str = "TBD",
    risk_tier: str = "TBD",
    evidence_level: str = "example_only_design",
) -> str:
    """Return a blank five-record adoption packet for WORKLOAD."""
    slug = re.sub(r"[^A-Za-z0-9._-]+", "-", workload).strip("-") or "workload"
    return f"""# Adoption packet: {slug}

**Shared record identity:** workload `{slug}`; revision `{revision}`; owner/reviewer role `{owner}`;
date `{date}`; evidence level `{evidence_level}`; risk tier `{risk_tier}`.

## 1. Boundary record — `BR-{slug}-1`

| ID | Crossing | Allowed path and enforcing authority | Unauthorized attempt to refuse |
|---|---|---|---|
| C1 | TBD | TBD | TBD |

## 2. Capability contract — `CC-{slug}-1`

TBD

### Acceptance matrix

| Probe | Crossing | Input / action | Required observable outcome |
|---|---|---|---|
| P01 | C1 | TBD | TBD |

## 3. Placement decision — `PD-{slug}-1`

TBD

## 4. Desired-state record — `DS-{slug}-1`

TBD

## 5. Recovery rehearsal record — `RR-{slug}-1`

TBD

All runtime checks are **NOT RUN** until observed at the named boundary.
"""


def rules() -> dict:
    """Machine-readable summary of the structural rules check() enforces."""
    return {
        "name": "boundarykit-adoption-packet",
        "version": 1,
        "sections": [
            {"name": name, "id_prefix": prefix} for name, prefix in SECTION_SPECS
        ],
        "identity_fields": list(_IDENTITY_FIELDS),
        "crossing_id_pattern": r"^C\d+$",
        "probe_id_pattern": r"^P\d+$",
        "probe_must_reference_crossing": True,
        "design_evidence_keywords": list(EVIDENCE_LEVEL_KEYWORDS),
        "design_requires_not_run": True,
    }
