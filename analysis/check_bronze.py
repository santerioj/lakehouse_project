import pandas as pd

# Lê os dados da camada bronze
df = pd.read_parquet("../output/bronze_clientes")

# Ver primeiras linhas
print(df.head())

# Ver esquema (colunas e tipos)
print(df.dtypes)

# Contar registros
print("Total de registros:", len(df))

# Estatísticas básicas
print(df.describe())

# Valores únicos de uma coluna
print("Valores únicos de nome:", df["nome"].unique()[:10])

# Agrupamento simples
print(df.groupby("nome").size())

