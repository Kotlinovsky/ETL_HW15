from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = (
    SparkSession.builder
    .appName("KafkaReader")
    .getOrCreate()
)

spark.sparkContext.setLogLevel("WARN")

df = (
    spark.readStream
    .format("kafka")
    .option("kafka.bootstrap.servers", "kafka:9092")
    .option("subscribe", "etl_topic")
    .option("startingOffsets", "earliest")
    .load()
)

messages = (
    df.select(
        col("key").cast("string").alias("key"),
        col("value").cast("string").alias("value"),
        col("topic"),
        col("partition"),
        col("offset"),
        col("timestamp")
    )
)

query = (
    messages.writeStream
    .format("console")
    .option("truncate", "false")
    .start()
)

query.awaitTermination()
