# bigdata-2025
this is the big data class homework in 2025 in UCAS.
# 这是2025年大数据课程的小练习

参考https://dblab.xmu.edu.cn/blog/2652/
我本意是想要用ml模块做一些很好玩的事情的。。。。。
## 使用流程

本质上就是一个静态网页

* 使用**web.py**通过几个json文件（包含数据集统计信息）生成网页（有图表和数据）
* 使用connect.py通过Spark和HDFS进行数据统计
* 这里使用了Python语言，就是使用Pyspark将sql语言转换为HDFS。

可以通过**run.sh**直接运行，但路径要正确

使用前做好HDFS和Spark服务的启动



pyspark

https://github.com/AlexIoannides/pyspark-example-project

交易数据分析样例

https://dblab.xmu.edu.cn/blog/2652/

用户画像数据集

https://tianchi.aliyun.com/dataset/109052

系统截图，意思表现出来就行。

github 上现成的项目+数据集csv

https://github.com/AtinMaiti/RFM-analysis-on-Pyspark/tree/master
