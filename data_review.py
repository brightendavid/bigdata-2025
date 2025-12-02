# -*- coding: utf-8 -*-
from pyspark import SparkContext
from pyspark.sql import SparkSession
from pyspark.sql.functions import split
from pyspark.sql.types import StructType, StructField, StringType, IntegerType
from pyspark.sql.functions import udf, array, lit, when
from pyspark.sql.types import ArrayType, IntegerType
from pyspark.ml.feature import VectorAssembler
from pyspark.sql.functions import size, countDistinct, avg
# 截断至最大长度50，前端填充0
def pad_sequence(seq, max_len=50, pad_value=0):
    if len(seq) >= max_len:
        return seq[-max_len:]  # 取末尾50个
    else:
        return [pad_value]*(max_len - len(seq)) + seq  # 前端填充



sc = SparkContext('local', 'spark_project')
sc.setLogLevel('WARN')
spark = SparkSession.builder.getOrCreate()

schema = StructType([
    StructField("id", StringType(), True),
    StructField("sentiment", StringType(), True),
    StructField("review", IntegerType(), True)
])

df = spark.read.format('com.databricks.spark.csv').options(header='true', inferschema='true').load('train.csv')
df.createOrReplaceTempView("data")

df = df.withColumn("item_list_array", split("review", " "))

from pyspark.ml.feature import Word2Vec



pad_udf = udf(pad_sequence, ArrayType(IntegerType()))
df_padded = df.withColumn("padded_items", pad_udf("item_list"))

df_processed = (df
    .withColumn("padded_items", pad_udf("item_list"))
    .withColumn("seq_len", size("padded_items"))
)

# 3. Embedding生成
word2vec = Word2Vec(vectorSize=10, inputCol="item_list", outputCol="item_vec")
df_embedded = word2vec.fit(df_processed).transform(df_processed)

# 4. 模型训练与评估
assembler = VectorAssembler(inputCols=["seq_len", "item_vec"], outputCol="features")
df_final = assembler.transform(df_embedded)


df.show()