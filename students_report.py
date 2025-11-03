#!/usr/bin/env python3
"""
students_report.py

Reads students.json and writes report.csv with id,name,average sorted by average desc.
Handles missing JSON file gracefully.
"""

import json
import csv
import os
import sys
from statistics import mean

JSON_FILENAME = "students.json"
CSV_FILENAME = "report.csv"


def load_students(json_path):
    try:
        with open(json_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data
    except FileNotFoundError:
        print(f"Missing file: {json_path}. Please ensure {JSON_FILENAME} is present.")
        return None
    except json.JSONDecodeError as e:
        print(f"Failed to parse {json_path}: {e}")
        return None


def compute_averages(students):
    results = []
    for s in students:
        scores = s.get("scores", [])
        avg = round(mean(scores), 2) if scores else 0.00
        results.append({"id": s.get("id", ""), "name": s.get("name", ""), "average": avg})
    return results


def write_csv(results, csv_path):
    try:
        with open(csv_path, "w", newline="", encoding="utf-8") as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=["id", "name", "average"]) 
            writer.writeheader()
            for row in results:
                writer.writerow(row)
        print(f"Wrote report to {csv_path}")
    except Exception as e:
        print(f"Failed to write CSV: {e}")


def main():
    cwd = os.getcwd()
    json_path = os.path.join(cwd, JSON_FILENAME)
    students = load_students(json_path)
    if students is None:
        sys.exit(1)

    results = compute_averages(students)
    # sort by average descending
    results.sort(key=lambda x: x["average"], reverse=True)
    csv_path = os.path.join(cwd, CSV_FILENAME)
    write_csv(results, csv_path)


if __name__ == "__main__":
    main()
