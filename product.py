import pandas as pd

# Đọc dữ liệu từ file CSV
df = pd.read_csv("products_data.csv")

# Tính doanh thu = price * units_sold
df["revenue"] = df["price"] * df["units_sold"]

# Lọc sản phẩm có doanh thu > 100.000 Euro
task1_result = df[df["revenue"] > 10000][["title", "revenue"]]


# In kết quả
print(task1_result)