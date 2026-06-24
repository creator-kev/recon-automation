"""Data models for recon-automation output."""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import List, Optional


@dataclass
class ReconTarget:
    domain: str
    program: str = "unknown"
    base_dir: Optional[Path] = None

    def outdir(self, stamp: str | None = None) -> Path:
        date_str = stamp or Path.home().joinpath("pentest/bugbounty/recon").name
        # default layout: ~/pentest/bugbounty/recon/<program>/<date>
        return Path.home() / "pentest" / "bugbounty" / "recon" / self.program / date_str


@dataclass
class SubdomainResult:
    source: str
    items: List[str] = field(default_factory=list)


@dataclass
class LiveHost:
    url: str
    status_code: Optional[int] = None
    title: Optional[str] = None
    tech: List[str] = field(default_factory=list)
    ip: Optional[str] = None
    cdn: Optional[str] = None


@dataclass
class ReconOutput:
    target: ReconTarget
    subdomains: List[str] = field(default_factory=list)
    live_hosts: List[LiveHost] = field(default_factory=list)
    urls: List[str] = field(default_factory=list)
    findings: List[str] = field(default_factory=list)
