import pandas as pd

# Tạo dữ liệu mẫu
data = [
    [1, "Manila", 1, 1846153, 43, 17, 43062, 111532, "Philippines"],
    [2, "Mandaluyong", 1, 425758, 21, 8, 20369, 52703, "Philippines"],
    [3, "Pateros", 1, 65227, 2, 1, 31261, 80588, "Philippines"],
    [4, "Caloocan", 1, 1661584, 53, 21, 31351, 81303, "Philippines"],
    [5, "Bnei Brak", 1, 212666, 7, 3, 30467, 77702, "Israel"],
    [6, "Kathmandu", 1, 846, 7, 3, 289, 75565, "Nepal"],
    [7, "Dhaka", 1, 890, 7, 3, 295, 75456, "Bangladesh"],
    [8, "Makati", 1, 629616, 22, 9, 28619, 74054, "Philippines"],
    [9, "Manhattan", 1, 1628701, 59, 23, 27544, 71340, "United States"],
    [10, "Port-au-Prince", 1, 987310, 35, 14, 27395, 70953, "Haiti"],
    [11, "Levallois-Perret", 1, 64937, 2, 1, 26413, 68767, "France"],
    [12, "Vincennes", 1, 49891, 2, 1, 26413, 67637, "France"],
    [13, "Le Pré-Saint-Gervais", 1, 17950, 1, 0, 26463, 66435, "France"]
]

# Các cột
columns = ["Index", "City", "Rank", "Population", "Area KM2", "Area M2",
           "Density KM2", "Density M2", "Country"]

# Tạo DataFrame
df = pd.DataFrame(data, columns=columns)

# Lưu thành file CSV
df.to_csv("cities_population.csv", index=False, encoding='utf-8-sig')

print("✅ Đã tạo file cities_population.csv thành công!")
