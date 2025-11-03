# File Management & Data Processing Utility

This project implements a Python utility that automates file management tasks and simple data processing.

Contents
- `file_manager.py` - main script implementing Tasks 1-6 (file creation, backup, logging, deletion)
- `students_report.py` - Task 7: reads `students.json` and writes `report.csv` with averages
- `students.json` - sample data file for testing

How to run

1. Cloning the repository:


```bash
git clone https://github.com/mutaician/file-management--data-processing.git
cd file-management--data-processing
```

1. Run the main file manager script (interactive):

```bash
python3 file_manager.py
```

You will be prompted to enter five student names and asked whether to delete a file.

2. Run the report generator:

```bash
python3 students_report.py
```

This reads `students.json` and creates `report.csv` sorted by average score (descending).


Dependencies
- Uses the Python standard library only (no external packages required).
