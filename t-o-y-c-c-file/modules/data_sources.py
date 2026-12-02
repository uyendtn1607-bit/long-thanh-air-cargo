from pathlib import Path
import json
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'data'
CAPACITY_TONNES_YEAR=1_200_000

def load_market_data(): return pd.read_csv(DATA/'vietnam_air_cargo.csv')
def load_sources(): return json.loads((DATA/'sources.json').read_text(encoding='utf-8'))
def load_shipments(): return pd.read_csv(DATA/'sample_shipments.csv')
def load_flights(): return pd.read_csv(DATA/'sample_flights.csv')
