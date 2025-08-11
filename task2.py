import pandas as pd

df = pd.read_csv('cities_population.csv') 

df["Country"] = df["Country"].str.strip() 

country_counts = df["Country"].value_counts()

countries_ge3 = country_counts[country_counts >= 3]

print("🔹 Các quốc gia có từ 3 thành phố trở lên:")
print(countries_ge3.to_string())