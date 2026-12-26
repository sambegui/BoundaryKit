"""Command line entry point for BoundaryKit packet tooling."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path

from . import __version__
from .packet import check, rules, scaffold
from .doctor import run as doctor_run


def _cmd_check(args: argparse.Namespace) -> int:
    exit_code = 0
    for raw_path in args.paths:
        path = Path(raw_path)
        try:
            text = path.read_text(encoding="utf-8")
        except OSError as exc:
            print(f"boundarykit: cannot read {path}: {exc}", file=sys.stderr)
            exit_code = max(exit_code, 2)
            continue
        problems, summary = check(text)
        if args.json:
            print(json.dumps({
                "path": str(path),
                "ok": not problems,
                "problems": problems,
                "record_ids": summary.record_ids,
                "crossings": len(summary.crossings),
                "probes": len(summary.probes),
                "evidence_level": summary.evidence_level,
            }, sort_keys=True))
            if problems:
                exit_code = max(exit_code, 1)
            continue
        if problems:
            print(f"FAIL  {path}")
            for problem in problems:
                print(f"  - {problem}")
            exit_code = max(exit_code, 1)
            continue
        print(f"OK    {path}")
        print(f"  records: {', '.join(summary.record_ids) or 'none'}")
        print(
            f"  crossings: {len(summary.crossings)}  probes: {len(summary.probes)}"
            f"  evidence level: {summary.evidence_level or 'unknown'}"
        )
    return exit_code


def _cmd_doctor(args: argparse.Namespace) -> int:
    checks = doctor_run(args.path)
    print("boundarykit doctor")
    for item in checks:
        print(f"  {item.level:<5} {item.name:<14} {item.detail}")
    return 1 if any(item.level == "fail" for item in checks) else 0


def _cmd_schema(args: argparse.Namespace) -> int:
    print(json.dumps(rules(), indent=2, sort_keys=True))
    return 0


def _ask(label: str, default: str | None = None) -> str:
    suffix = f" [{default}]" if default is not None else ""
    try:
        answer = input(f"{label}{suffix}: ")
    except EOFError:
        answer = ""
    answer = answer.strip()
    return answer or (default or "")


def _cmd_new(args: argparse.Namespace) -> int:
    workload = args.workload
    fields: dict[str, str] = {}
    if args.interactive:
        if not workload:
            workload = _ask("workload slug (e.g. demo-work)")
        if not workload:
            print("boundarykit: workload slug is required", file=sys.stderr)
            return 2
        fields["owner"] = _ask("owner/reviewer role", "operator")
        fields["risk_tier"] = _ask("risk tier", "L1 bounded read-only")
        fields["revision"] = _ask("revision", "0")
        fields["date"] = _ask("date", date.today().isoformat())
        fields["evidence_level"] = _ask("evidence level", "example_only_design")
    elif not workload:
        print("boundarykit: workload is required (or use --interactive)", file=sys.stderr)
        return 2
    template = scaffold(workload, **fields)
    if args.out:
        Path(args.out).write_text(template, encoding="utf-8")
        print(f"wrote {args.out}")
    else:
        print(template, end="")
    return 0


def _cmd_init(args: argparse.Namespace) -> int:
    from .init_project import init

    for message in init(Path(args.path).expanduser(), packet=args.packet):
        print(message)
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="boundarykit",
        description="Check and scaffold BoundaryKit adoption packets.",
    )
    parser.add_argument("--version", action="version", version=f"boundarykit {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p_check = sub.add_parser("check", help="check an adoption packet markdown file")
    p_check.add_argument("paths", nargs="+", help="packet .md file(s) to check")
    p_check.add_argument("--json", action="store_true", help="print the result as JSON")
    p_check.set_defaults(func=_cmd_check)

    p_doctor = sub.add_parser("doctor", help="check local readiness for BoundaryKit")
    p_doctor.add_argument(
        "path",
        nargs="?",
        default=None,
        help="packet file or directory to inspect (default: current directory)",
    )
    p_doctor.set_defaults(func=_cmd_doctor)

    p_schema = sub.add_parser("schema", help="print the packet structure rules as JSON")
    p_schema.set_defaults(func=_cmd_schema)

    p_new = sub.add_parser("new", help="print a blank five-record adoption packet")
    p_new.add_argument("workload", nargs="?", help="workload slug used in the record ids")
    p_new.add_argument("--interactive", action="store_true", help="prompt for the shared identity fields")
    p_new.add_argument("-o", "--out", help="write to this file instead of stdout")
    p_new.set_defaults(func=_cmd_new)

    p_init = sub.add_parser("init", help="create packets/ and a pre-commit config in a project")
    p_init.add_argument("path", nargs="?", default=".", help="project directory (default: current directory)")
    p_init.add_argument("--packet", help="also write a starter packet for this workload slug")
    p_init.set_defaults(func=_cmd_init)

    args = parser.parse_args(argv)
    return args.func(args)
