# Transaction Anomaly Detector

Robust z-score anomaly detection for transaction amounts with human-readable explanations.

Part of the **Financial Forensics Suite** by S M Nazmuz Sakib: 20 offline, auditable analytical tools for banking and finance.

![Transaction Anomaly Detector cover](docs/cover.png)

## Scope, ethics and responsible use

This tool analyses financial data **you are authorised to process**. It runs
entirely offline, makes no network calls, and never uploads records.

- Use it for defensive investigation, internal audit and education only.
- Statistical flags are leads for a qualified human investigator, never proof
  of fraud, and never an automated basis for denying a customer service.
- Validate every model and threshold on your own data and document false
  positives before using results operationally.
- Respect applicable privacy, banking-secrecy and AML regulations.

## Windows executable

Download `finforensic-anomaly-detector.exe` from this repository's [Releases](../../releases) page, or build it yourself with PyInstaller. No Python installation is required to run the EXE.

```powershell
.\finforensic-anomaly-detector.exe --input transactions.csv --output report.json
```

![Demo](docs/demo.mp4)

## Run from source

```bash
pip install -e ".[test]"
python cli.py --input transactions.csv --output report.json
pytest -q
```

python detector.py --input transactions.csv --output anomalies.json
finforensic-anomaly-detector.exe --input transactions.csv --output anomalies.json --threshold 3

## Detailed use cases

1. Review a day's card transactions and surface unusually large amounts for manual review.
2. Monitor a corporate expense feed for outliers before month-end closing.
3. Teach students how robust statistics avoid being skewed by a single huge value.
4. Pre-filter a dataset so investigators focus on the most unusual records first.

## Input format

A CSV file with columns appropriate to the analysis, or a JSON list of objects. The tool writes a JSON report with a `summary` field.

## Copyright

Copyright (c) 2026 S M Nazmuz Sakib. All rights reserved.
Contact: 48468223+Sakibpedia@users.noreply.github.com
Licensed under the MIT License — see [LICENSE](LICENSE).
