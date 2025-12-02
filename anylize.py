# -*- coding: utf-8 -*-
from pyspark import SparkContext
from pyspark.sql import SparkSession
from pyspark.sql.types import StringType, DoubleType, IntegerType, StructField, StructType
import json
import os

sc = SparkContext('local', 'spark_project')
sc.setLogLevel('WARN')
spark = SparkSession.builder.getOrCreate()
# 从HDFS中读取数据集为DataFrame
# spark ml model
from pyspark.ml.classification import LogisticRegression
from pyspark.ml.evaluation import MulticlassClassificationEvaluator

# read data in unix
df = spark.read.format('com.databricks.spark.csv').options(header='true', inferschema='true').load('train.csv')
df.createOrReplaceTempView("data")



def save(path, data):
    with open(path, 'w') as f:
        f.write(data)



def train():
    # train
    # 划分训练集和测试集
    train_df, test_df = df.randomSplit([0.8, 0.2], seed=42)

    # 训练逻辑回归模型
    lr = LogisticRegression(featuresCol="review", labelCol="sentiment")
    model = lr.fit(train_df)

    # 预测与评估
    predictions = model.transform(test_df)
    evaluator = MulticlassClassificationEvaluator(labelCol="sentiment", predictionCol="prediction", metricName="accuracy")
    accuracy = evaluator.evaluate(predictions)
    print(f"模型准确率: {accuracy:.4f}")



if __name__ == "__main__":
    base = "static/"
    if not os.path.exists(base):
        os.mkdir(base)



