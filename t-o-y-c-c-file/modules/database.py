"""Small SQLite repository for cargo records; demo records remain labelled simulated."""
import sqlite3
from pathlib import Path
import pandas as pd
from modules.cargo_manager import COLUMNS,validate_shipments

DB_PATH=Path(__file__).resolve().parents[1]/'data'/'cargo.db'
def _connect():
    con=sqlite3.connect(DB_PATH);con.execute('''CREATE TABLE IF NOT EXISTS shipments (
      shipment_id TEXT PRIMARY KEY, origin TEXT NOT NULL, destination TEXT NOT NULL,
      cargo_type TEXT NOT NULL, weight_kg REAL NOT NULL CHECK(weight_kg>0),
      volume_m3 REAL NOT NULL CHECK(volume_m3>0), ship_date TEXT NOT NULL,
      deadline TEXT NOT NULL, priority INTEGER NOT NULL CHECK(priority BETWEEN 1 AND 5),
      status TEXT NOT NULL)''');return con
def read_shipments():
    with _connect() as con:return pd.read_sql_query('SELECT * FROM shipments ORDER BY shipment_id',con)[COLUMNS]
def save_shipments(frame):
    clean=validate_shipments(frame)
    with _connect() as con:
        con.execute('BEGIN')
        con.execute('DELETE FROM shipments')
        clean.to_sql('shipments',con,if_exists='append',index=False)
    return clean
