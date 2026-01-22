# AWS Security Hub Evidence Exporter (Public Overview)

[![CI](https://github.com/Pharns/aws-securityhub-evidence-exporter/actions/workflows/ci.yml/badge.svg)](https://github.com/Pharns/aws-securityhub-evidence-exporter/actions/workflows/ci.yml)
![Status](https://img.shields.io/badge/status-public--safe-brightgreen)
![Scope](https://img.shields.io/badge/scope-read--only-blue)
![License](https://img.shields.io/badge/license-proprietary-lightgrey)

Export Security Hub findings into audit-ready evidence files. Public-safe overview with synthetic outputs.

## What This Is
- Read-only Security Hub findings export
- CSV and summary output for audit evidence
- Simple CLI for evidence collection

## Controls Mapped (Sample)
- SOC 2: CC7
- NIST CSF: DE.CM

## Repository Layout
```
script/
  export_findings.py
examples/
  findings-summary.json
  findings.csv
```

## Run (Read-Only)
```bash
python script/export_findings.py --region us-east-1
```

## Example Outputs (Synthetic)
- `examples/findings-summary.json`
- `examples/findings.csv`

## Disclaimer
Public-safe overview. No production data included.
