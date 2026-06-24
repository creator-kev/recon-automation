# recon-automation

Python recon pipeline for bug bounty and penetration testing.

## Status
Scaffolded 2026-06-24. Core package structure and CLI are in place. External tool integration is a future step.

## Goal
Automate reconnaissance:
- subdomain enumeration
- live host detection
- technology fingerprinting
- content discovery
- vulnerability scanning
- summary reporting

## Install
```bash
pip install -e .
```

## Usage
```bash
recon example.com "My Program"
```

## Tests
```bash
pytest tests/
```

## License
MIT
