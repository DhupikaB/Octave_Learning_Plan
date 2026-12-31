"""Make small, made-up data files for practising the PySpark User Guide, Chapters 1 and 7.

Run it from the course folder:
    python 02-pyspark/make_mock_data.py

It writes into 02-pyspark/data/. Spark's own writer needs extra Hadoop tools
(winutils) on Windows, so this script uses plain Python (csv, json) and
pyarrow (Parquet and ORC) instead. Every name and number here is invented.
"""

import csv
import json
from pathlib import Path

import pyarrow as pa
import pyarrow.orc as orc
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


# Chapter 7: messier files to practise read options

# Semicolons between values, and the word NULL where a value is missing
SEMICOLON_LINES = [
    "id;name;age;department;salary",
    "1;Nimal P.;30;HR;85000.0",
    "2;Kavya S.;25;Finance;NULL",
    "3;Ruwan D.;35;IT;150000.0",
    "4;Anika F.;NULL;Marketing;78000.0",
    "5;Tharindu W.;41;IT;175000.0",
    "6;Sara M.;33;NULL;110000.0",
    "7;Dilan K.;23;IT;NULL",
    "8;Mala R.;38;HR;98000.0",
]

# Two broken rows: a word where a number should be, and too many values
MESSY_LINES = [
    "id,name,age",
    "1,Nimal P.,30",
    "2,Kavya S.,twenty-five",
    "3,Ruwan D.,35",
    "4,Anika F.,28,extra,values",
    "5,Tharindu W.,41",
]

NOTES = [
    "Spark splits data into partitions.",
    "A DataFrame is immutable.",
    "Transformations are lazy and actions run the work.",
    "Parquet stores data by column.",
    "Spark reads many file formats.",
]

# Sales split into folders by year, the way Spark's partitionBy writes them
SALES = {
    2025: [{"month": 11, "shop": "Colombo", "amount": 1200.0}, {"month": 12, "shop": "Kandy", "amount": 800.0}],
    2026: [{"month": 1, "shop": "Colombo", "amount": 1500.0}, {"month": 1, "shop": "Galle", "amount": 600.0},
           {"month": 2, "shop": "Kandy", "amount": 900.0}],
}


def write_lines(path, lines):
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    DATA.mkdir(exist_ok=True)
    write_csv(DATA / "employees.csv", EMPLOYEES)
    write_json_multiline(DATA / "employees.json", EMPLOYEES)
    write_csv(DATA / "staff.csv", STAFF)
    write_json_lines(DATA / "staff.jsonl", STAFF)
    pq.write_table(pa.Table.from_pylist(STAFF), DATA / "staff.parquet")
    write_csv(DATA / "departments.csv", DEPARTMENTS)
    orc.write_table(pa.Table.from_pylist(STAFF), DATA / "staff.orc")
    write_lines(DATA / "staff_semicolon.csv", SEMICOLON_LINES)
    write_lines(DATA / "staff_messy.csv", MESSY_LINES)
    write_lines(DATA / "notes.txt", NOTES)
    for year, rows in SALES.items():
        folder = DATA / "sales" / f"year={year}"
        folder.mkdir(parents=True, exist_ok=True)
        pq.write_table(pa.Table.from_pylist(rows), folder / "part-0.parquet")
    for path in sorted(DATA.iterdir()):
        print(f"wrote {path.name}")


if __name__ == "__main__":
    main()
