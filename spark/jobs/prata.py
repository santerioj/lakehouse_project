from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("PrataLayer").getOrCreate()

#clientes = spark.read.table("local.bronze_clientes").dropna()
#produtos = spark.read.table("local.bronze_produtos").dropna()
#funcionarios = spark.read.table("local.bronze_funcionarios").dropna()
#vendas = spark.read.table("local.bronze_vendas").dropna()

#vendas_integradas = vendas \
#    .join(clientes, "cliente_id") \
#    .join(produtos, "produto_id") \
#    .join(funcionarios, "funcionario_id")

#vendas_integradas.writeTo("local.prata_vendas_integradas").overwritePartitions()

# Lê os dados da camada bronze
clientes_bronze = spark.read.parquet("/opt/spark/work-dir/output/bronze_clientes")

# Exemplo de transformação: selecionar colunas relevantes
clientes_prata = clientes_bronze.select("cliente_id", "nome", "valor")

# Exibe algumas linhas para validar
clientes_prata.show(5)

# Salva os dados transformados em Parquet na camada prata
clientes_prata.write.mode("overwrite").parquet("/opt/spark/work-dir/output/prata_clientes")

spark.stop()
