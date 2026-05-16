from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("BronzeLayer").getOrCreate()

clientes = spark.read.csv("data/clientes.csv", header=True, inferSchema=True)
produtos = spark.read.csv("data/produtos.csv", header=True, inferSchema=True)
funcionarios = spark.read.csv("data/funcionarios.csv", header=True, inferSchema=True)
vendas = spark.read.csv("data/vendas.csv", header=True, inferSchema=True)

# Lê o CSV de clientes
clientes = spark.read.csv("data/clientes.csv", header=True, inferSchema=True)

# Salva os dados em formato Parquet na camada bronze
clientes.write.mode("overwrite").parquet("/opt/spark/work-dir/output/bronze_clientes")
#clientes.writeTo("local.bronze_clientes").createOrReplace()

produtos.write.mode("overwrite").parquet("/opt/spark/work-dir/output/bronze_produtos")
#produtos.writeTo("local.bronze_produtos").createOrReplace()

funcionarios.write.mode("overwrite").parquet("/opt/spark/work-dir/output/bronze_funcionarios")
#funcionarios.writeTo("local.bronze_funcionarios").createOrReplace()

vendas.write.mode("overwrite").parquet("/opt/spark/work-dir/output/bronze_vendas")
#vendas.writeTo("local.bronze_vendas").createOrReplace()


# Encerra a sessão
spark.stop()

