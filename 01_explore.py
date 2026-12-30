import pandas as pd

df = pd.read_csv("data/tg.csv")
df = df[["PSMILES", "labels.Exp_Tg(K)", "meta.polymer_class", "meta.reliability"]]
df.columns = ["psmiles", "tg", "family", "reliability"]

print(df.shape)
print(df["tg"].describe())
print(df["reliability"].value_counts())
print(df["family"].value_counts().head(5))