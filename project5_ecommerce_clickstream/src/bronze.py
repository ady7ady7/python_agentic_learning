import sys
import os
from pyspark.sql import SparkSession, functions as F
from pyspark.sql.types import StructType, StructField, StringType, IntegerType, LongType, DoubleType


os.environ['PYSPARK_PYTHON'] = sys.executable #req to avoid Pyspark crashes
os.environ['PYSPARK_DRIVER_PYTHON'] = sys.executable

RAW_DIR = 'project5_ecommerce_clickstream/data/raw'
BRONZE_PATH = 'project5_ecommerce_clickstream/data/bronze/events'
MONTH_FILES = {'2019-10': '2019-Oct.csv', '2019-11': '2019-Nov.csv'}
SCHEMA = StructType([
    StructField('event_time',    StringType(),  True),
    StructField('event_type',    StringType(),  True),
    StructField('product_id',    IntegerType(), True),
    StructField('category_id',   LongType(),    True),
    StructField('category_code', StringType(),  True),
    StructField('brand',         StringType(),  True),
    StructField('price',         DoubleType(),  True),
    StructField('user_id',       IntegerType(), True),
    StructField('user_session',  StringType(),  True),
])

def get_spark():
    spark = (SparkSession.builder.appName('bronze').master('local[*]')
             .config('spark.driver.memory', '8g')
             .config('spark.sql.session.timeZone', 'UTC')
             .getOrCreate())
    spark.conf.set('spark.sql.sources.partitionOverwriteMode', 'dynamic')
    return spark


def read_raw(spark, month):
    return spark.read.csv(f'{RAW_DIR}/{MONTH_FILES[month]}', header=True, schema=SCHEMA)



def to_bronze(raw_df):
    
    df = (raw_df
            .withColumn('event_time', F.to_timestamp(F.substring('event_time', 1, 19)))
            .withColumn('month', F.date_format('event_time', 'yyyy-MM'))
            .withColumn('ingested_at', F.current_timestamp())
            )
    return df

def write_bronze(bronze_df):
    '''
    Saves the bronze df into a parquet file (BRONZE PATH) partitioned in months.
    '''
    
    bronze_df.write.mode('overwrite').partitionBy('month').parquet(BRONZE_PATH)
    
    
def check(spark, raw_df, month):
    
    back = spark.read.parquet(BRONZE_PATH).filter(F.col('month') == month)
    
    n_src = raw_df.count()
    n_back = back.count()
    n_null = back.filter(F.col('event_time').isNull()).count()  
    assert n_src == n_back, f'{month}: {n_src} rows in CSV, {n_back} in bronze'
    assert n_null == 0, f'There are {n_null} nulls!'
    print(f'{month}: OK, {n_back} rows')
    
    
    
if __name__ == '__main__':
    month = sys.argv[1]
    spark = get_spark()
    raw_df = read_raw(spark, month)
    write_bronze(to_bronze(raw_df))
    check(spark, raw_df, month)
    