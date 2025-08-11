# Nhập dữ liệu
gross = float(input("Nhập lương trước thuế (triệu VND): "))
status = int(input("Nhập tình trạng hôn nhân (1: Độc thân, 2: Đã lập gia đình, 3: Bố/mẹ đơn thân): "))

# Xác định thuế suất dựa trên tình trạng hôn nhân
if status == 1:
    tax_rate = 0.05  # Độc thân
elif status == 2:
    tax_rate = 0.03  # Đã lập gia đình
elif status == 3:
    tax_rate = 0.02  # Bố/mẹ đơn thân
else:
    print("Tình trạng hôn nhân không hợp lệ!")
    exit()

# Tính lương sau thuế
tax_amount = gross * tax_rate
net_salary = gross - tax_amount

# In kết quả
print(f"Thuế suất áp dụng: {tax_rate*100}%")
print(f"Tiền thuế phải nộp: {tax_amount:.2f} triệu VND")
print(f"Lương thực nhận: {net_salary:.2f} triệu VND")
