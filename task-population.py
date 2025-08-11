# import pandas as pd

# # Đọc file
# file_path = r"C:\Users\hoang\Desktop\ml-basic\world_population.csv"
# df = pd.read_csv(file_path)

# # Chuyển cột "2022 Population" sang dạng số
# df['2022 Population'] = pd.to_numeric(df['2022 Population'], errors='coerce')

# # Lấy 10 quốc gia đông dân nhất
# top10_pop = df.sort_values('2022 Population', ascending=False).head(10)

# # Lấy 10 quốc gia ít dân nhất
# bottom10_pop = df.sort_values('2022 Population', ascending=True).head(10)

# # In kết quả
# print("🔹 Top 10 quốc gia đông dân nhất:")
# print(top10_pop[['Country/Territory', '2022 Population']].to_string(index=False))

# print("\n🔹 Top 10 quốc gia ít dân nhất:")
# print(bottom10_pop[['Country/Territory', '2022 Population']].to_string(index=False))


import pandas as pd

# Đọc file CSV
df = pd.read_csv('cities_population.csv')

# Xóa dấu phẩy trong cột Population và chuyển sang int
df['Population'] = df['Population'].str.replace(',', '').astype(int)

# 10 thành phố đông dân nhất
top10 = df.sort_values('Population', ascending=False).head(10)
print("🔹 Top 10 thành phố đông dân nhất:")
print(top10[['City', 'Population']].to_string(index=False))

# 10 thành phố ít dân nhất
bottom10 = df.sort_values('Population', ascending=True).head(10)
print("\n🔹 Top 10 thành phố ít dân nhất:")
print(bottom10[['City', 'Population']].to_string(index=False))
