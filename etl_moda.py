import pandas as pd
from tabulate import tabulate

df = pd.read_csv("dados_moda.csv")

mapa_marcas = {
    "miu miu": "Miu Miu",
    "prada": "Prada",
    "farm": "Farm",
    "chanel": "Chanel",
    "armani": "Armani",
    "giorgio armani": "Armani",
    "louis vuitton": "Louis Vuitton",
    "louis-vuitton": "Louis Vuitton"
}
df["marca"] = df["marca"].str.lower().map(mapa_marcas).fillna(df["marca"])

taxas = {"USD": 6.0, "EUR": 6.5, "BRL": 1.0}
df["preco_brl"] = df.apply(lambda r: r["preco"] * taxas[str(r["moeda"]).upper()], axis=1)

df["data_lancamento"] = pd.to_datetime(df["data_lancamento"], errors="coerce")
df = df[(df["data_lancamento"] >= "2019-01-01") & (df["data_lancamento"] <= "2025-11-10")]

df = df.dropna(subset=["preco_brl"])
df["estoque"] = df["estoque"].fillna(0).astype(int)

def limitar_outliers(grupo):
    q1 = grupo["preco_brl"].quantile(0.25)
    q3 = grupo["preco_brl"].quantile(0.75)
    iqr = q3 - q1
    lim_inf = max(q1 - 1.5 * iqr, 0)
    lim_sup = q3 + 1.5 * iqr
    grupo["preco_brl_ajustado"] = grupo["preco_brl"].clip(lim_inf, lim_sup)
    return grupo

df = df.groupby("marca", group_keys=False).apply(limitar_outliers)

df["receita_potencial_brl"] = (df["preco_brl_ajustado"] * df["estoque"]).round(2)

df.to_csv("dados_moda_tratados.csv", index=False, encoding="utf-8")

resumo = df.groupby("marca").agg(
    produtos=("produto", "count"),
    preco_medio_brl=("preco_brl_ajustado", "mean"),
    estoque_total=("estoque", "sum"),
    avaliacao_media=("avaliacao", "mean"),
    receita_total_brl=("receita_potencial_brl", "sum")
).round(2)

resumo["preco_medio_brl"] = resumo["preco_medio_brl"].map("{:,.2f}".format)
resumo["receita_total_brl"] = resumo["receita_total_brl"].map("{:,.2f}".format)

print("==== RESUMO POR MARCA ====\n")
print(tabulate(resumo, headers="keys", tablefmt="fancy_grid", showindex=True))