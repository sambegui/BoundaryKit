"""Command line entry point for BoundaryKit packet tooling."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import __version__
from .packet import check, scaffold


def _cmd_check(args: argparse.Namespace) -> int:
    path = Path(args.path)
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"boundarykit: cannot read {path}: {exc}", file=sys.stderr)
        return 2
    problems, summary = check(text)
    if problems:
        print(f"FAIL  {path}")
        for problem in problems:
            print(f"  - {problem}")
        return 1
    print(f"OK    {path}")
    print(f"  records: {', '.join(summary.record_ids) or 'none'}")
    print(
        f"  crossings: {len(summary.crossings)}  probes: {len(summary.probes)}"
        f"  evidence level: {summary.evidence_level or 'unknown'}"
    )
    return 0


def _cmd_new(args: argparse.Namespace) -> int:
    template = scaffold(args.workload)
    if args.out:
        Path(args.out).write_text(template, encoding="utf-8")
        print(f"wrote {args.out}")
    else:
        print(template, end="")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="boundarykit",
        description="Check and scaffold BoundaryKit adoption packets.",
    )
    parser.add_argument("--version", action="version", version=f"boundarykit {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p_check = sub.add_parser("check", help="check an adoption packet markdown file")
    p_check.add_argument("path", help="path to the packet .md file")
    p_check.set_defaults(func=_cmd_check)

    p_new = sub.add_parser("new", help="print a blank five-record adoption packet")
    p_new.add_argument("workload", help="workload slug used in the record ids")
    p_new.add_argument("-o", "--out", help="write to this file instead of stdout")
    p_new.set_defaults(func=_cmd_new)

    args = parser.parse_args(argv)
    return args.func(args)
