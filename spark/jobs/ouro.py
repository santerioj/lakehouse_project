from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("OuroLayer").getOrCreate()

#vendas = spark.read.table("local.prata_vendas_integradas")

#faturamento_cliente = vendas.groupBy("cliente_id").sum("valor")
#faturamento_produto = vendas.groupBy("produto_id").sum("valor")
#faturamento_funcionario = vendas.groupBy("funcionario_id").sum("valor")

#faturamento_cliente.writeTo("local.ouro_faturamento_cliente").overwritePartitions()
#faturamento_produto.writeTo("local.ouro_faturamento_produto").overwritePartitions()
#faturamento_funcionario.writeTo("local.ouro_faturamento_funcionario").overwritePartitions()

# Lê os dados da camada prata
clientes_prata = spark.read.parquet("/opt/spark/work-dir/output/prata_clientes")

# Exemplo de agregação: contar clientes por domínio de email
clientes_ouro = clientes_prata.groupBy("nome").count()

# Exibe algumas linhas para validar
clientes_ouro.show(5)

# Salva os dados agregados em Parquet na camada ouro
clientes_ouro.write.mode("overwrite").parquet("/opt/spark/work-dir/output/ouro_clientes")

spark.stop()

