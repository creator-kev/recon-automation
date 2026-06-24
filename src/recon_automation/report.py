"""Markdown summary generator for recon results."""
from __future__ import annotations

from pathlib import Path
from recon_automation.models import ReconRunner


def write_summary_markdown(runner: ReconRunner, path: Path | None = None) -> Path:
    outdir = runner.outdir
    dest = path or outdir / "SUMMARY.md"
    lines = [
        f"# Recon Summary: {runner.target.program} ({runner.target.domain})",
        "",
        "This is an auto-generated project scaffold.",
        "Real recon pipeline integration is a future step.",
    ]
    dest.write_text("\n".join(lines))
    return dest
