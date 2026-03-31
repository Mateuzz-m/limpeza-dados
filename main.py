import pandas as pd

df = pd.read_csv("dados_sujos.csv")

print("Dados originais:")
print(df)

df = df.drop_duplicates()

df["idade"] = pd.to_numeric(df["idade"], errors="coerce")
df["salario"] = pd.to_numeric(df["salario"], errors="coerce")

df["idade"] = df["idade"].fillna(df["idade"].mean())
df["salario"] = df["salario"].fillna(df["salario"].mean())

df = df[df["idade"] >= 18]

df["faixa_salarial"] = df["salario"].apply(
    lambda x: "Alta" if x > 3000 else "Baixa"
)

print("\nDados tratados:")
print(df)

df.to_csv("dados_tratados.csv", index=False)