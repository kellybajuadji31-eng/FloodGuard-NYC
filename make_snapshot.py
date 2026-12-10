"""Copy the finished mart table from PostgreSQL into floodguard_mart.db (SQLite).

Run once after notebook 02, from the project folder:
    python make_snapshot.py

03_app.py uses this snapshot automatically when POSTGRES_URI is not set,
so the app can run on another computer without PostgreSQL or MongoDB.
The snapshot holds only the aggregated mart table - no credentials.
"""
import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

TABLE = "mart_neighborhood_flood_risk"
source_uri = os.getenv("POSTGRES_URI")
if not source_uri:
    raise SystemExit("POSTGRES_URI is missing from .env - it should point at the database notebook 02 filled.")

df = pd.read_sql(f"SELECT * FROM {TABLE}", create_engine(source_uri))

snapshot = BASE_DIR / "floodguard_mart.db"
snapshot.unlink(missing_ok=True)
df.to_sql(TABLE, create_engine(f"sqlite:///{snapshot}"), index=False)
print(f"Saved {len(df)} rows to {snapshot.name}")
