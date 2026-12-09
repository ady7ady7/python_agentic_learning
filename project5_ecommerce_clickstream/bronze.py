import sys
from pyspark.sql import SparkSession, functions as F
from pyspark.sql.types import StructType, StructField, StringType, IntegerType, LongType, DoubleType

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
    
    raw_df = raw_df.limit(5)
    df = (raw_df
            .withColumn('event_time', F.to_timestamp(F.substring('event_time', 1, 19)))
            .withColumn('month', F.date_format('event_time', 'M-y'))
            .withColumn('ingested_at', F.current_timestamp())
            )
    return df