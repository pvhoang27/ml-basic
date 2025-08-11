import pandas as pd

df = pd.read_csv('cities_population.csv')

df["Population"] = (
    df["Population"]
    .astype(str).str.replace(",", "", regex=False)
    .astype("int64")
)

# 3) 10 thành phố đông dân nhất
top10 = df.sort_values("Population", ascending=False).head(10)
print("🔹 Top 10 thành phố đông dân nhất:")
print(top10[["City", "Country", "Population"]].to_string(index=False))