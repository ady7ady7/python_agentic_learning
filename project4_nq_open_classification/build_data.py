
from pathlib import Path
import pandas as pd
import numpy as np

RAW_PATH = Path('usatechidxusd_m1_2015-12-18_to_2026-12-18.csv')
DATA_DIR = Path('project4_nq_open_classification/data')
BRONZE_PATH = DATA_DIR / 'bronze_nq_m1.parquet'
SILVER_BARS_PATH = DATA_DIR / 'silver_nq_m1.parquet'
DAYS_PATH = DATA_DIR / 'silver_days.parquet'
FULL_DAY_BARS = 390


def build_bronze(raw_path):
    """Read the raw CSV, add et_time (UTC -> America/New_York), check it, return it."""
    df = pd.read_csv(raw_path)
    raw_rows = len(df)
    ts = pd.to_datetime(df['timestamp']) #converting to datetime in a separate series
    ts = ts.dt.tz_localize('UTC') #these are UTC times
    df['et_time'] = ts.dt.tz_convert('America/New_York') #DST handled + converted into et_time
    df['session_date'] = (df['et_time'] + pd.Timedelta(hours = 6)).dt.date
    df['HH:MM'] = df['et_time'].dt.time
    
    
    df['session_min_total'] = df['et_time'].dt.hour * 60 + df['et_time'].dt.minute
    conditions = [
        df['session_min_total'].between(570, 959), #9:30-15:59 rth
        df['session_min_total'].between(960, 1079)  #16:00-17:59 post
    ]
    choices = ['rth', 'post']
    df['session'] = np.select(conditions, choices, default= 'overnight') #each bar with a session status

    
    
    #basic checks - no rows are deleted here though, just fetching raw data
    assert (df['high'] >= df['low']).all(), 'Found a bar with low > high'
    assert df['et_time'].is_unique, 'Found duplicate timestamps'
    assert df[['open', 'high', 'low', 'close']].isna().sum().sum() == 0, 'Found NaNs in prices'
    
    return df, raw_rows


def build_days(bronze):
    """One row per ET date that has any RTH bar: session_date, n_bars, has_0930, status."""
    
    bronze['hour'] = bronze['et_time'].dt.hour
    bronze['minute'] = bronze['et_time'].dt.minute
    bronze['year'] = bronze['et_time'].dt.year
    
    #filtered to rth time - 9:30 ET - 16:00 ET
    rth_df = bronze[
        (bronze['et_time'].dt.time >= pd.Timestamp('09:30').time()) &
        (bronze['et_time'].dt.time <= pd.Timestamp('15:59').time())
    ]
    
    #bar count checks
    
    daily_df = rth_df.groupby(['session_date']).agg(
        daily_open = ('open', 'first'),
        daily_high = ('high', 'max'),
        daily_low = ('low', 'min'),
        daily_close = ('close', 'last'),
        first_timestamp = ('HH:MM', 'first'),
        n_bars = ('et_time', 'count'),
        year = ('year', 'first')
    ).reset_index()
    #additional check whether 9:30 is the first_candle for each day
    daily_df['has_0930'] = daily_df['first_timestamp'] == pd.Timestamp('09:30').time()
    
    #currently holding texpected days as a hardcoded value AT THE TOP, this could change later, depending on the needs

    conditions = [
        ~daily_df['has_0930'], #check for 9:30 bar
        daily_df['n_bars'] < FULL_DAY_BARS * 0.6, #check for early closes
        daily_df['n_bars'] < FULL_DAY_BARS, #check if any candles are missing
    ]
    choices = ['no_0930', 'early_close', 'missing_bars']
    
    daily_df['status'] = np.select(conditions, choices, default='valid') #each day with a status
    days = len(daily_df)
    
    return daily_df, days


def build_silver_bars(bronze, days):
    """RTH bars of the days with status 'valid' only."""
    
    
    silver_bars = bronze.merge(days[['session_date', 'status']], how = 'left', on = 'session_date', validate = 'm:1')
    silver_bars['status'] = silver_bars['status'].fillna('no_rth')
    valid_days = silver_bars['session_date'].nunique()
    
    return silver_bars, days, valid_days


def reconcile(raw_rows, bronze, days, silver_bars):
    """Assert that the counts add up between the layers."""
    
    assert len(bronze) == raw_rows
    assert len(silver_bars) == len(bronze), 'Silver has a different number of bars than bronze!'
    assert (silver_bars['session'] == 'rth').sum() == days['n_bars'].sum(), 'Silver bars has a different number of rth bars than rth session!'
    assert days['status'].value_counts().sum() == len(days) 
    assert silver_bars['session'].notna().all(), 'There is at least one N/A session'


if __name__ == '__main__':
    df, raw_rows = build_bronze(raw_path=RAW_PATH)
    daily_bronze_df, bronze_days = build_days(df)
    
    
    silver_df, bronze_days, valid_days = build_silver_bars(df, daily_bronze_df)
    reconcile(raw_rows, df, daily_bronze_df, silver_df)
    
    
    

    #save bronze parquet
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    df.to_parquet(BRONZE_PATH)
    print('Raw bronze data properly saved into Parquet')
    daily_bronze_df.to_parquet(DAYS_PATH)
    print('Daily bronze data properly saved into Parquet')
    silver_df.to_parquet(SILVER_BARS_PATH)
    print('Daily silver data properly saved into Parquet')


    RAW_PATH = Path('usatechidxusd_m1_2015-12-18_to_2026-12-18.csv')
    DATA_DIR = Path('project4_nq_open_classification/data')
    BRONZE_PATH = DATA_DIR / 'bronze_nq_m1.parquet'
    SILVER_BARS_PATH = DATA_DIR / 'silver_nq_rth_m1.parquet'
    DAYS_PATH = DATA_DIR / 'silver_days.parquet'

    valid_days_per_year = daily_bronze_df.groupby(['year']).agg(
        valid_days = ('status', 'count')
    )
    most_missing_bars = daily_bronze_df.iloc[daily_bronze_df['n_bars'].idxmin()]



    print(f'Bronze raw rows: {len(df)}, bronze daily: {len(daily_bronze_df)}, silver rows: {len(silver_df)}')
    print(f'''File sizes: 
        
        Raw bronze CSV: {Path.stat('usatechidxusd_m1_2015-12-18_to_2026-12-18.csv').st_size}
        Raw bronze parquet: {Path.stat(BRONZE_PATH).st_size}
        
        Daily bronze parquet: {Path.stat(DAYS_PATH).st_size}
        Daily silver parquet: {Path.stat(SILVER_BARS_PATH).st_size}
        ''')

    print(f'Valid days per year: {valid_days_per_year}') #2015 - it's because our dataset starts from Dec 2015 XD
    print(f'The day with the most missing bars: {most_missing_bars}')#sesion_date           2017-07-03 - Independence Day
