#similitud_pyspark.py
from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = SparkSession.builder.appName("Similitud").master('local[*]').getOrCreate()
df = spark.read.parquet("tfidf_data")

df1 = df.select(F.col('doc').alias('doc1'), F.col('texto').alias('palabra'), F.col('tfidf').alias('tfidf1'))
df2 = df.select(F.col('doc').alias('doc2'), F.col('texto').alias('palabra'), F.col('tfidf').alias('tfidf2'))

producto = df1.join(df2, 'palabra')
producto = producto.withColumn('producto', F.col('tfidf1') * F.col('tfidf2'))

numerador = producto.groupBy('doc1', 'doc2').agg(F.sum('producto').alias('dot_product'))
norma1 = df.groupBy('doc').agg(F.sum(F.col('tfidf') * F.col('tfidf')).alias('norma_sq'))
norma1 = norma1.withColumn('norma', F.sqrt(F.col('norma_sq')))

resultado = numerador.join(norma1.select(F.col('doc').alias('doc1'), F.col('norma').alias('norma1')), 'doc1')
resultado = resultado.join(norma1.select(F.col('doc').alias('doc2'), F.col('norma').alias('norma2')), 'doc2')
resultado = resultado.withColumn('similitud', F.col('dot_product') / (F.col('norma1') * F.col('norma2')))
resultado = resultado.select('doc1', 'doc2', 'similitud')
resultado.write.mode("overwrite").parquet("similitudes")

print("Similitudes calculadas")
spark.stop()
