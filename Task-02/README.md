# Swynex Internship – Task 02
## Network Log Analysis

### 1. Project Overview
This project analyzes synthetic network log data as part of the Swynex Security Analyst Internship.

The main objective is to group events by asset, analyze severity and decisions, and identify records that require further investigation.

### 2. Tools Used
- Kali Linux
- Python 3
- CSV module
- Collections module
- Nano text editor

### 3. Input Files
- `input/practice-data.csv` – Synthetic network event records.
- `input/data-dictionary.csv` – Field descriptions.

The input contains 24 records and 6 fields.

### 4. Analysis Performed
- Grouped events by asset.
- Counted high, medium and low severity events.
- Counted allowed, denied and review decisions.
- Identified potentially inconsistent records.
- Generated separate CSV reports.

### 5. Output Files
- `output/log-analysis.csv`
- `output/inconsistency-report.csv`

Three assets were analyzed:
- LAB-01
- LAB-02
- LAB-03

Total events analyzed: 24.

Two records were flagged for investigation because their event type was `access_denied` while their decision was `allow`.

These are investigation candidates, not confirmed false positives.

### 6. Validation
Three validation cases were completed:

| Test | Description | Result |
|---|---|---|
| T01 | Normal input | PASS |
| T02 | Empty input | PASS |
| T03 | Invalid asset | PASS |

Evidence is stored in `validation/evidence/`.

### 7. Assumptions and Limitations
- All input data is synthetic.
- Valid assets are LAB-01, LAB-02 and LAB-03.
- Inconsistent records are flagged for investigation.
- Actual false positives cannot be confirmed without ground-truth information.
- This is a simulated practice lab, not a real client audit.

### 8. How to Run

```bash
python3 scripts/log_analyzer.py
```

### 9. Conclusion
Successfully completed synthetic network log analysis, asset-wise event grouping, inconsistency identification and validation testing as part of Swynex Internship Task 02.
