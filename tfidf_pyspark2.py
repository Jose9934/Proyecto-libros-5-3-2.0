#tfidf_pyspark.py
from pyspark.sql import SparkSession
from pyspark.sql.functions import split, lower, explode, regexp_replace, size
import os

spark = SparkSession.builder.appName("TFIDF").master('local[*]').getOrCreate()

archivos = [f'libros_gutenberg/{f}' for f in os.listdir('libros_gutenberg') if f.endswith('.txt')]
datos = []
for archivo in archivos:
    with open(archivo, 'r', encoding='utf-8', errors='ignore') as f:
        datos.append((os.path.basename(archivo), f.read()))

df = spark.createDataFrame(datos, ['doc', 'texto'])
df_limpio = df.withColumn('texto', regexp_replace('texto', '[^a-zA-Z0-9 \n]', ''))
df_words = df_limpio.withColumn('texto', split(lower(df_limpio['texto']), "\\s+"))
df_words = df_words.withColumn('size', size('texto'))
df_words = df_words.withColumn('texto', explode('texto'))

from pyspark.sql import functions as F

df_TF = df_words.groupBy('doc', 'texto').agg(F.count('texto').alias('tf'))
df_IDF = df_TF.groupBy('texto').agg(F.count('doc').alias('df'))
total_docs = df.count()
df_IDF = df_IDF.withColumn('idf', F.log(F.lit(total_docs) / F.col('df')))
df_TFIDF = df_TF.join(df_IDF, 'texto')
df_TFIDF = df_TFIDF.withColumn('tfidf', F.col('tf') * F.col('idf'))
df_TFIDF.write.mode("overwrite").parquet("tfidf_data")
print("TF-IDF calculado")
spark.stop()
