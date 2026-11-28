# Pratiksha Pange

**Email:** 1272250056@mitwpu.edu.in

**Assignment:** Aeron AI Research Engineer Intern – Weather Station Data Quality Assessment

**GitHub Repository:** https://github.com/Pratiksha-0612/pratiksha-pange

**Screen Recording:** To be added after recording.

## 1. Project Overview

This project analyzes weather data collected from eight volunteer-run weather stations over a six-week period.

The objective is to identify data-quality problems, detect unreliable measurements, and recommend suitable actions such as keeping, correcting, or excluding affected observations.

## 2. Technologies Used

- Python
- Python CSV module
- HTML
- CSS
- PowerShell
- GitHub

## 3. Project Files

| File | Description |
|---|---|
| `checker.py` | Python program for detecting data-quality issues. |
| `flags.csv` | Output containing detected data-quality flags. |
| `report.html` | Network health report for the coordinator. |
| `DECISIONS.md` | Explanation of investigation findings and decisions. |
| `README.md` | Project documentation. |
| `ai_logs/` | Assignment-related AI conversation logs. |

## 4. Data Quality Findings

The checker identified four findings:

| Station | Issue | Recommended Action |
|---|---|---|
| S05 | 451 invalid relative humidity readings above 100%. | Exclude affected RH readings. |
| S06 | 36 timestamps contain conflicting duplicate measurements. | Exclude affected records pending verification. |
| S08 | 144 timestamps contain identical duplicate records. | Retain one copy of each record. |
| S08 | 214 expected timestamps are missing. | Exclude the missing interval; do not interpolate. |

## 5. How to Run the Program

**Run command:**

```bash
python checker.py <dataset_folder>
```

Replace `<dataset_folder>` with the path to a dataset folder containing the expected `data` directory and station CSV files.

For example, when the dataset is in the current project folder:

```bash
python checker.py .
```

The program generates `flags.csv` in the current working directory.

## 6. Data Privacy

The original weather dataset is not included in this public repository. The checker is designed to work with another dataset folder following the same expected structure.

## 7. Conclusion

The analysis identified data-quality concerns at S05, S06 and S08. S06 is recommended as the first priority for a technician visit because of conflicting weather records and GPS timing inconsistencies.

The project demonstrates automated data-quality checking, investigation of sensor and timestamp issues, and evidence-based decisions about data reliability.
