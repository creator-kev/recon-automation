"""Recon runner implementing the standard pentest recon pipeline."""
from __future__ import annotations

import shutil
from pathlib import Path
from typing import List, Optional

from recon_automation.models import LiveHost, ReconOutput, ReconTarget


class ReconRunner:
    def __init__(self, target: ReconTarget) -> None:
        self.target = target
        self.output = ReconOutput(target=target)
        self.outdir = target.outdir()

    def ensure_dirs(self) -> None:
        dirs = [
            self.outdir / "subdomains",
            self.outdir / "live",
            self.outdir / "tech",
            self.outdir / "content",
            self.outdir / "vulns",
            self.outdir / "raw",
        ]
        for d in dirs:
            d.mkdir(parents=True, exist_ok=True)

    def run(self) -> ReconOutput:
        self.ensure_dirs()
        # Placeholder: actual execution commands live in a future implementation step.
        self._write_summary()
        return self.output

    def _collect_subdomains(self) -> List[str]:
        return []

    def _collect_live_hosts(self) -> List[LiveHost]:
        return []

    def _write_summary(self) -> None:
        from recon_automation.report import write_summary_markdown

        write_summary_markdown(self)
