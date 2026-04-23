import pandas as pd

# EXTRAÇÃO (robusta)
df = pd.read_csv(
    r"D:\etl-projeto\data\entrada.csv",
    sep=None,              # detecta automaticamente , ; ou \t
    engine="python",
    encoding="utf-8-sig"   # remove BOM se existir
)

# LIMPEZA DE COLUNAS (remove qualquer sujeira invisível)
df.columns = (
    df.columns
    .str.strip()
    .str.replace('\ufeff', '', regex=False)
    .str.replace('\xa0', '', regex=False)
    .str.lower()
)

print("Colunas detectadas:", df.columns.tolist())
print("\nDados carregados:")
print(df)

# TRANSFORMAÇÃO
def gerar_mensagem(nome):
    return f"Olá {nome}, temos uma oferta especial para você!"

# Garante que a coluna existe (fail-safe)
if "nome" not in df.columns:
    raise Exception(f"Coluna 'nome' não encontrada. Colunas disponíveis: {df.columns.tolist()}")

df["mensagem"] = df["nome"].astype(str).apply(gerar_mensagem)

print("\nDados transformados:")
print(df)

# CARREGAMENTO
df.to_csv(r"D:\etl-projeto\data\saida.csv", index=False, encoding="utf-8-sig")

print("\nArquivo salvo com sucesso!")