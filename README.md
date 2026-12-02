# PAN Card Data Validation and Processing

An exercise in data cleaning, format validation, duplicate removal and summary reporting using Python, Pandas, regular expressions and Excel. This is not government-issued identity verification or a KYC compliance tool.

## Original project results

| Metric | Count |
|---|---:|
| Input records (reported in supplied workbook) | 10,000 |
| Valid under original script rules | 3,193 |
| Invalid under original script rules | 5,832 |
| Removed before classification (reported difference) | 975 |
| Classified unique rows | 9,025 |

The supplied result workbook contains 9,025 unique classified rows; status counts agree with its summary. The original raw input workbook is not included, so the 10,000 input count and separate blank/duplicate counts cannot be independently verified. The 975 difference includes removed blanks and duplicates, not necessarily 975 missing PANs.

## Original results visual

![Original reported PAN validation results](screenshots/05_PAN_Reported_Validation_Results.png)

The image is a visualization of original reported totals. Its “unresolved” label refers to the 975 records not present in the classified output, rather than a separate unresolved classification.

## Workflow

1. Normalize text by trimming whitespace and converting to uppercase.
2. Remove blank records and duplicates.
3. Check length and the exercise's letter/digit pattern.
4. Check adjacent repetition and sequential characters under the exercise's rules.
5. Classify records and export details and summary to Excel.

## Code review and corrected demonstration

`src/original_validation.py` preserves the script supplied in the archive. Its sequence check evaluates the whole identifier, not the five-letter and four-digit segments separately. Seven records marked valid in the supplied output contain an ascending sequence in one of these segments. The revised demonstration checks segments independently and reports blank and duplicate removals separately. These are exercise-specific restrictions, not authoritative PAN issuance rules.

The historical metrics above are **not** results of the revised demonstration.

## Run the synthetic demonstration

```bash
python -m pip install -r requirements.txt
python src/validate_demo.py
```

The script reads `data/synthetic_demo.csv` and writes `reports/demo_results.xlsx`. The example data is generated solely to test validation branches; it is not intended to identify anyone.

## Files and privacy

- `src/original_validation.py`: supplied original script.
- `src/validate_demo.py`: revised practice implementation.
- `data/synthetic_demo.csv`: generated sample input.
- `reports/original_summary.csv`: aggregate historical counts.
- `screenshots/`: original results visualization.

The supplied archive's row-level PAN output and problem-statement PDF are excluded from this public-ready package. Do not publish real PAN identifiers. Confirm the rights to redistribute the supplied original script, and credit the exercise source before publishing.
