# 这是2025年大数据课程

的小练习

参考https://dblab.xmu.edu.cn/blog/2652/

## 使用流程

本质上就是一个静态网页

* 使用**web.py**通过几个json文件（包含数据集统计信息）生成网页（有图表和数据）
* 使用connect.py通过Spark和HDFS进行数据统计
* 这里使用了Python语言，就是使用Pyspark将sql语言转换为HDFS。

可以通过**run.sh**直接运行，但路径要正确

使用前做好HDFS和Spark服务的启动

