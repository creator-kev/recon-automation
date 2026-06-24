"""Tests for recon-automation."""
from __future__ import annotations

from pathlib import Path
from recon_automation.models import ReconOutput, ReconTarget


def test_recon_target_defaults():
    target = ReconTarget(domain="example.com", program="test")
    assert target.domain == "example.com"
    assert target.program == "test"
    out = target.outdir("2026-06-24")
    assert out.name == "2026-06-24"
    assert out.parent.name == "test"
    assert out.parent.parent.name == "recon"


def test_recon_output_accepts_lists():
    output = ReconOutput(target=ReconTarget(domain="example.com"))
    output.subdomains = ["a.example.com", "b.example.com"]
    assert len(output.subdomains) == 2
