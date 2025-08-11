luong = input("Nhap luong: ")
marry = int(input("Nhap tinh trang hon nhan (1: Doc than, 2: Da lap gia dinh, 3: Bo/me don than): "))

if marry == 1:
    tax_rate = 0.05  # Độc thân
elif marry == 2:
    tax_rate = 0.03  # Đã lập gia đình
elif marry == 3:
    tax_rate = 0.02  # Bố/mẹ đơn thân

final = luong - luong * tax_rate

print(final)
