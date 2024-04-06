from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("Spark Processor") \
    .getOrCreate()

data = spark.read.option("multiline", "true").json("file.json")

data.createOrReplaceTempView("data")

json = spark.sql("""
   SELECT 
       concat_ws(', ', split(author.author_name, ' ')[1], split(author.author_name, ' ')[2], split(author.author_name, ' ')[0]) AS author_name,
       author.author_inst AS author_inst,
       initcap(trim(category)) AS category,
       date_format(rel_date, 'dd/MM/yyyy') AS rel_date
   FROM 
       (SELECT explode(rel_authors) AS author, category, rel_date FROM data LIMIT 1000) AS transformed
""")

json.write.mode("append").json("transformed")

spark.stop()
