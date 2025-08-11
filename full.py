def marital_rate(status: int) -> float:
    """
    a) Thuế theo tình trạng hôn nhân
    1: Độc thân 5%, 2: Đã lập gia đình 3%, 3: Bố/mẹ đơn thân 2%
    """
    return {1: 0.05, 2: 0.03, 3: 0.02}.get(status, 0.05)

def child_deduction(n_children: int) -> float:
    """
    b) Giảm trừ theo số con
    0 con: 0%
    1 con: trừ 3%
    2 con: trừ 5%
    >=3 con: 5% + 1% cho mỗi con từ con thứ 3
    """
    if n_children <= 0:
        return 0.0
    if n_children == 1:
        return 0.03
    # 2 con: 5%, từ con thứ 3 thêm 1%/con
    return 0.05 + max(0, n_children - 2) * 0.01

def income_rate(gross: float) -> float:
    """
    c) Thuế theo mức lương trước thuế (triệu VND)
    <=10: 0%
    >10 đến <20: 10%
    >=20: 10% + lũy tiến 0.1% mỗi 1 triệu vượt 20, tối đa +5%
    """
    if gross <= 10:
        return 0.0
    if gross < 20:
        return 0.10
    extra_progressive = (gross - 20) * 0.001   # 0.1% = 0.001
    return 0.10 + min(extra_progressive, 0.05) # lũy tiến tối đa 5%

def age_rate(age: int) -> float:
    """
    d) Thuế theo độ tuổi
    18–30: 6%
    31–45: 9%
    46–60: giảm 0.1% cho mỗi tuổi so với 45
    >60: cố định 4%
    (<18: coi như 0% vì đề không nêu)
    """
    if 18 <= age <= 30:
        return 0.06
    if 31 <= age <= 45:
        return 0.09
    if 46 <= age <= 60:
        return max(0.0, 0.09 - (age - 45) * 0.001)
    if age > 60:
        return 0.04
    return 0.0

def net_salary(gross: float, age: int, status: int, n_children: int):
    A = marital_rate(status)
    B = child_deduction(n_children)
    C = income_rate(gross)
    D = age_rate(age)

    total_tax_rate = A - B + C + D
    # Chặn biên an toàn
    total_tax_rate = max(0.0, min(1.0, total_tax_rate))

    tax_amount = gross * total_tax_rate
    net = gross - tax_amount
    breakdown = {
        "hon_nhan_%": round(A * 100, 2),
        "giam_tru_con_%": round(B * 100, 2),
        "theo_thu_nhap_%": round(C * 100, 2),
        "theo_tuoi_%": round(D * 100, 2),
        "tong_thue_%": round(total_tax_rate * 100, 2),
        "tien_thue_trieu": round(tax_amount, 3),
        "luong_thuc_nhan_trieu": round(net, 3),
    }
    return breakdown

# ====== Chạy chương trình ======
if __name__ == "__main__":
    gross = float(input("Nhập lương trước thuế (triệu VND): "))
    age = int(input("Nhập tuổi: "))
    status = int(input("Tình trạng hôn nhân (1: Độc thân, 2: Đã lập gia đình, 3: Bố/mẹ đơn thân): "))
    n_children = int(input("Số con: "))

    kq = net_salary(gross, age, status, n_children)

    print("\n--- KẾT QUẢ CHI TIẾT ---")
    print(f"a) Theo hôn nhân: {kq['hon_nhan_%']}%")
    print(f"b) Giảm trừ số con: -{kq['giam_tru_con_%']}%")
    print(f"c) Theo mức lương: {kq['theo_thu_nhap_%']}%")
    print(f"d) Theo độ tuổi: {kq['theo_tuoi_%']}%")
    print(f"=> Tổng thuế suất: {kq['tong_thue_%']}%")
    print(f"Tiền thuế phải nộp: {kq['tien_thue_trieu']} triệu VND")
    print(f"Lương thực nhận: {kq['luong_thuc_nhan_trieu']} triệu VND")
 