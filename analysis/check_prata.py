import pandas as pd

# Lê os dados da camada prata
df = pd.read_parquet("../output/prata_clientes")

# 1. Ver primeiras linhas
print(df.head())

# 2. Ver esquema (colunas e tipos)
print(df.dtypes)

# 3. Contar registros
print("Total de registros:", len(df))

# 4. Estatísticas básicas
print(df.describe())

# 5. Valores únicos de uma coluna
print("Valores únicos de nome:", df["nome"].unique()[:10])

# 6. Agrupamento simples
print(df.groupby("nome").size())

