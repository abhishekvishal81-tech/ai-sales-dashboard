"""Deterministic lead scoring and isolated, local SQLite persistence."""
from contextlib import contextmanager
import csv
import io
import math
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

DEMO = [
    ("Demo: Northwind", "AI voice agent", 75000, "High"),
    ("Demo: Bluebird", "Sales automation", 40000, "Medium"),
    ("Demo: Pinecrest", "CRM reporting", 15000, "Low"),
    ("Demo: Silverline", "AI voice agent", 60000, "High"),
]
STATUSES = ("Hot Lead", "Warm Lead", "Cold Lead")
URGENCIES = ("Low", "Medium", "High")

def calculate_score(budget, urgency, product):
    if isinstance(budget, bool) or not isinstance(budget, (int, float)) or not math.isfinite(budget) or not 0 <= budget <= 1e10:
        raise ValueError("Budget must be a valid nonnegative amount.")
    if urgency not in URGENCIES:
        raise ValueError("Choose Low, Medium or High urgency.")
    if not isinstance(product, str):
        raise ValueError("Product interest must be text.")
    score = (30 if budget > 50000 else 20 if budget > 20000 else 0) + (40 if urgency == "High" else 20 if urgency == "Medium" else 0) + (20 if product.strip() else 0)
    return score, "Hot Lead" if score >= 80 else "Warm Lead" if score >= 50 else "Cold Lead"

@contextmanager
def connect(path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(path)
    db.row_factory = sqlite3.Row
    db.execute("CREATE TABLE IF NOT EXISTS leads (id INTEGER PRIMARY KEY, time TEXT NOT NULL, name TEXT NOT NULL, product TEXT NOT NULL, budget REAL NOT NULL, urgency TEXT NOT NULL, score INTEGER NOT NULL, status TEXT NOT NULL)")
    db.execute("CREATE TABLE IF NOT EXISTS meta (key TEXT PRIMARY KEY)")
    try:
        with db:
            yield db
    finally:
        db.close()

def add_lead(path, name, product, budget, urgency):
    name, product = name.strip(), product.strip()
    if not name or not product or len(name)>100 or len(product)>100:
        raise ValueError("Enter both name and product (1-100 characters).")
    score, status = calculate_score(budget, urgency, product)
    with connect(path) as db:
        db.execute("INSERT INTO leads (time,name,product,budget,urgency,score,status) VALUES (?,?,?,?,?,?,?)",
            (datetime.now(timezone.utc).isoformat(timespec="seconds"), name, product, budget, urgency, score, status))
    return score, status

def seed_demo(path):
    with connect(path) as db:
        if db.execute("SELECT 1 FROM meta WHERE key='seeded'").fetchone():
            return
        for name, product, budget, urgency in DEMO:
            score,status=calculate_score(budget,urgency,product)
            db.execute("INSERT INTO leads (time,name,product,budget,urgency,score,status) VALUES (?,?,?,?,?,?,?)",
                ("2026-12-23T00:00:00+00:00",name,product,budget,urgency,score,status))
        db.execute("INSERT INTO meta VALUES ('seeded')")

def records(path):
    with connect(path) as db:
        return [dict(row) for row in db.execute("SELECT * FROM leads ORDER BY id DESC")]

def csv_export(rows):
    stream=io.StringIO(newline="")
    writer=csv.DictWriter(stream,fieldnames=["id","time","name","product","budget","urgency","score","status"])
    writer.writeheader()
    for row in rows:
        # Prefix spreadsheet formula characters for safe CSV opening; keep database unchanged.
        safe = {k: ("'" + v if isinstance(v,str) and v.lstrip().startswith(("=","+","-","@","\t","\r")) else v) for k,v in row.items()}
        writer.writerow(safe)
    return stream.getvalue()
