#recomendar.py
from pyspark.sql import SparkSession
from pyspark.sql.functions import col
import sys

spark = SparkSession.builder.appName("Recomendar").master('local[*]').getOrCreate()

if len(sys.argv) < 2:
    df = spark.read.parquet("tfidf_data")
    libros = df.select("doc").distinct().collect()
    print("\nLibros disponibles:")
    for row in libros:
        print(f"  {row['doc']}")
else:
    libro = sys.argv[1]
    df = spark.read.parquet("similitudes")

    resultado = df.filter(col("doc1") == libro).filter(col("doc1") != col("doc2"))
    resultado = resultado.orderBy(col("similitud").desc())
    resultado = resultado.limit(10)

    print(f"\nRecomendaciones para: {libro}\n")
    recs = resultado.collect()
    for i in range(len(recs)):
        print(f"{i+1}. {recs[i]['doc2']}")

spark.stop()
