"""Make small, made-up data files for practising the PySpark User Guide, Chapter 1.

Run it from the course folder:
    python 02-pyspark/make_mock_data.py

It writes into 02-pyspark/data/. Spark's own writer needs extra Hadoop tools
(winutils) on Windows, so this script uses plain Python (csv, json) and
pyarrow (Parquet) instead. Every name and number here is invented.
"""

import csv
import json
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq

DATA = Path(__file__).parent / "data"

# Same shape as the guide's employees example: Employee ID, Role, Location
EMPLOYEES = [
    {"Employee ID": 19238, "Role": "Data Analyst", "Location": "Colombo"},
    {"Employee ID": 19239, "Role": "Software Engineer", "Location": "Colombo"},
    {"Employee ID": 19240, "Role": "IT Specialist", "Location": "Kandy"},
    {"Employee ID": 19241, "Role": "Data Analyst", "Location": "Galle"},
    {"Employee ID": 19242, "Role": "Recruiter", "Location": "Kandy"},
    {"Employee ID": 19243, "Role": "Product Manager", "Location": "Colombo"},
]

# A bigger table with more column types, for filters and later chapters
STAFF = [
    {"id": 1, "name": "Nimal P.", "age": 30, "department": "HR", "salary": 85000.0, "start_date": "2021-03-15", "is_remote": False},
    {"id": 2, "name": "Kavya S.", "age": 25, "department": "Finance", "salary": 92000.0, "start_date": "2023-07-01", "is_remote": True},
    {"id": 3, "name": "Ruwan D.", "age": 35, "department": "IT", "salary": 150000.0, "start_date": "2018-01-10", "is_remote": False},
    {"id": 4, "name": "Anika F.", "age": 28, "department": "Marketing", "salary": 78000.0, "start_date": "2022-11-20", "is_remote": True},
    {"id": 5, "name": "Tharindu W.", "age": 41, "department": "IT", "salary": 175000.0, "start_date": "2015-06-05", "is_remote": False},
    {"id": 6, "name": "Sara M.", "age": 33, "department": "Finance", "salary": 110000.0, "start_date": "2019-09-30", "is_remote": False},
    {"id": 7, "name": "Dilan K.", "age": 23, "department": "IT", "salary": 70000.0, "start_date": "2025-02-17", "is_remote": True},
    {"id": 8, "name": "Mala R.", "age": 38, "department": "HR", "salary": 98000.0, "start_date": "2017-04-12", "is_remote": False},
]

DEPARTMENTS = [
    {"department": "HR", "floor": 2, "manager": "Priya N."},
    {"department": "Finance", "floor": 3, "manager": "Ajith L."},
    {"department": "IT", "floor": 5, "manager": "Chamari B."},
    {"department": "Marketing", "floor": 4, "manager": "Hasini G."},
]


def write_csv(path, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


def write_json_multiline(path, rows):
    # One JSON array over many lines: read it with .option("multiline", "true")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(rows, f, indent=2)


def write_json_lines(path, rows):
    # One JSON object per line: Spark's default JSON format
    with open(path, "w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row) + "\n")


def main():
    DATA.mkdir(exist_ok=True)
    write_csv(DATA / "employees.csv", EMPLOYEES)
    write_json_multiline(DATA / "employees.json", EMPLOYEES)
    write_csv(DATA / "staff.csv", STAFF)
    write_json_lines(DATA / "staff.jsonl", STAFF)
    pq.write_table(pa.Table.from_pylist(STAFF), DATA / "staff.parquet")
    write_csv(DATA / "departments.csv", DEPARTMENTS)
    for path in sorted(DATA.iterdir()):
        print(f"wrote {path.name}")


if __name__ == "__main__":
    main()
