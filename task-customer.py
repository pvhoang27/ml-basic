import pandas as pd
import numpy as np

df = pd.read_csv('customers_dataset.csv')

result = df["educational_level"].value_counts()

print("🔹 Số lượng khách hàng theo trình độ học vấn:")
print(result.to_string())

print("test:")
print(result)
