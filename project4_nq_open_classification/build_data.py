from pathlib import Path
import pandas as pd

RAW_PATH = Path('usatechidxusd_m1_2015-12-18_to_2026-12-18.csv')
DATA_DIR = Path('project4_nq_open_classification/data')
BRONZE_PATH = DATA_DIR / 'bronze_nq_m1.parquet'
SILVER_BARS_PATH = DATA_DIR / 'silver_nq_rth_m1.parquet'
DAYS_PATH = DATA_DIR / 'silver_days.parquet'


def build_bronze(raw_path):
    """Read the raw CSV, add et_time (UTC -> America/New_York), check it, return it."""


def build_days(bronze):
    """One row per ET date that has any RTH bar: trade_date, n_bars, has_0930, status."""


def build_silver_bars(bronze, days):
    """RTH bars of the days with status 'valid' only."""


def reconcile(raw_rows, bronze, days, silver_bars):
    """Assert that the counts add up between the layers."""


if __name__ == '__main__':
    pass