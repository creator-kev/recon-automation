"""CLI entry point for recon-automation."""
from __future__ import annotations

import argparse
import sys
from datetime import date
from pathlib import Path

from recon_automation.models import ReconTarget
from recon_automation.runner import ReconRunner


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="recon",
        description="Recon automation for bug bounty and penetration testing",
    )
    parser.add_argument("domain", help="Target domain, e.g. example.com")
    parser.add_argument("program", nargs="?", default="unknown", help="Program name")
    parser.add_argument(
        "--stamp",
        default=str(date.today()),
        help="Date stamp for output folder",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Validate inputs without running tools",
    )

    args = parser.parse_args(argv)

    target = ReconTarget(domain=args.domain, program=args.program)
    runner = ReconRunner(target=target)

    if args.dry_run:
        print(f"[dry-run] target={args.domain} program={args.program}")
        return 0

    output = runner.run()
    print(f"Recon finished for {args.domain}. Output: {runner.outdir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
