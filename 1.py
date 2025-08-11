import pandas as pd
from pathlib import Path

# ====== CẤU HÌNH ======
DATA_PATH = "customers_dataset.csv"   # đổi nếu cần
OUT_DIR = Path("outputs_customers")
OUT_DIR.mkdir(exist_ok=True)

def main():
    # Đọc dữ liệu
    df = pd.read_csv(DATA_PATH)

    # Chuẩn hoá kiểu dữ liệu
    df["annual_income"]   = pd.to_numeric(df["annual_income"], errors="coerce")
    df["year_of_birth"]   = pd.to_numeric(df["year_of_birth"], errors="coerce")
    df["educational_level"] = df["educational_level"].astype(str).str.strip()
    df["marital_status"]    = df["marital_status"].astype(str).str.strip()

    # ===== Task 1: Thống kê số lượng khách hàng theo học vấn =====
    print("\n=== Task 1: Số lượng khách hàng theo trình độ học vấn ===")
    t1 = df["educational_level"].value_counts(dropna=False)
    print(t1.to_string())
    t1.to_csv(OUT_DIR / "task1_count_by_education.csv", header=["count"], encoding="utf-8-sig")

    # ===== Task 2: 20 khách hàng thu nhập cao nhất =====
    print("\n=== Task 2: Top 20 khách hàng có annual_income cao nhất ===")
    t2 = (
        df.sort_values("annual_income", ascending=False)
          .head(20)
          .reset_index(drop=True)
    )
    print(t2.to_string(index=False))
    t2.to_csv(OUT_DIR / "task2_top20_income.csv", index=False, encoding="utf-8-sig")

    # ===== Task 3: Sinh sau 1960 và annual_income > 50000 =====
    print("\n=== Task 3: Khách hàng sinh sau 1960 và income > 50,000 ===")
    t3 = df[(df["year_of_birth"] > 1960) & (df["annual_income"] > 50000)].reset_index(drop=True)
    print(t3.to_string(index=False))
    t3.to_csv(OUT_DIR / "task3_after1960_over50000.csv", index=False, encoding="utf-8-sig")

    # ===== Task 4: Kết hợp điều kiện của Task 2 & 3 =====
    # Cách 1 (Intersection): Vừa thuộc Top 20 income (Task 2) VÀ (born>1960 & income>50000)
    ids_top20 = set(t2["customer_id"].dropna().astype(str))
    cond_intersection = (
        (df["year_of_birth"] > 1960) &
        (df["annual_income"] > 50000) &
        (df["customer_id"].astype(str).isin(ids_top20))
    )
    t4_intersection = df[cond_intersection].sort_values("annual_income", ascending=False).reset_index(drop=True)

    # Cách 2 (Filter→Top20): Lọc born>1960 & income>50000 rồi lấy Top 20 theo income
    t4_filter_then_top20 = (
        df[(df["year_of_birth"] > 1960) & (df["annual_income"] > 50000)]
        .sort_values("annual_income", ascending=False)
        .head(20)
        .reset_index(drop=True)
    )

    print("\n=== Task 4 (Intersection): Thuộc Top20 income & (born>1960 & income>50000) ===")
    print(t4_intersection.to_string(index=False))
    t4_intersection.to_csv(OUT_DIR / "task4_intersection_top20_and_cond.csv", index=False, encoding="utf-8-sig")

    print("\n=== Task 4 (Filter→Top20): Lọc điều kiện rồi chọn Top 20 theo income ===")
    print(t4_filter_then_top20.to_string(index=False))
    t4_filter_then_top20.to_csv(OUT_DIR / "task4_filter_then_top20.csv", index=False, encoding="utf-8-sig")

    # ===== Task 5: Married hoặc Divorced =====
    print("\n=== Task 5: Khách hàng Married hoặc Divorced ===")
    t5 = df[df["marital_status"].isin(["Married", "Divorced"])].reset_index(drop=True)
    print(t5.to_string(index=False))
    t5.to_csv(OUT_DIR / "task5_married_or_divorced.csv", index=False, encoding="utf-8-sig")

    # ===== Task 6: Thu nhập trung bình theo học vấn =====
    print("\n=== Task 6: Thu nhập trung bình theo trình độ học vấn ===")
    t6 = (
        df.groupby("educational_level", dropna=True)["annual_income"]
          .mean()
          .round(2)
          .sort_values(ascending=False)
          .reset_index(name="avg_annual_income")
    )
    print(t6.to_string(index=False))
    t6.to_csv(OUT_DIR / "task6_avg_income_by_education.csv", index=False, encoding="utf-8-sig")

    # ===== Task 7: Thu nhập trung bình theo học vấn + tình trạng hôn nhân =====
    print("\n=== Task 7: Thu nhập trung bình theo học vấn + tình trạng hôn nhân ===")
    t7 = (
        df.groupby(["educational_level", "marital_status"], dropna=True)["annual_income"]
          .mean()
          .round(2)
          .reset_index(name="avg_annual_income")
          .sort_values(["educational_level", "avg_annual_income"], ascending=[True, False])
    )
    print(t7.to_string(index=False))
    t7.to_csv(OUT_DIR / "task7_avg_income_by_edu_and_marital.csv", index=False, encoding="utf-8-sig")

    print(f"\n✅ Done! Kết quả đã lưu vào thư mục: {OUT_DIR.resolve()}")

if __name__ == "__main__":
    main()
