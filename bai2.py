# 6 điểm và class
points = {
    "A": (1, 2, 1),
    "B": (3, 1, 1),
    "C": (2, 3, 1),
    "D": (5, 7, 2),
    "E": (8, 5, 2),
    "F": (7, 6, 2),
}

# Nhập H
s = input("Nhập tọa độ H (x y): ").strip().split()
xH, yH = float(s[0]), float(s[1])

# Tính khoảng cách Euclid (không dùng import)
dists = []  # (tên điểm, class, khoảng cách)
for name, (x, y, cls) in points.items():
    dx = xH - x
    dy = yH - y
    d = (dx*dx + dy*dy) ** 0.5
    dists.append((name, cls, d))

# a) Class theo điểm gần nhất
nearest = dists[0]
for t in dists[1:]:
    if t[2] < nearest[2]:
        nearest = t
class_a = nearest[1]

# b) Class theo trung bình khoảng cách đến từng class
sum_c1 = 0.0; n_c1 = 0
sum_c2 = 0.0; n_c2 = 0
for _, cls, d in dists:
    if cls == 1:
        sum_c1 += d; n_c1 += 1
    else:
        sum_c2 += d; n_c2 += 1

avg_c1 = sum_c1 / n_c1
avg_c2 = sum_c2 / n_c2
class_b = 1 if avg_c1 <= avg_c2 else 2

# In kết quả
print(f"a) Điểm gần nhất là {nearest[0]} (class {nearest[1]}). => Class của H: {class_a}")
print(f"b) Avg dist: class1 = {avg_c1:.4f}, class2 = {avg_c2:.4f}. => Class của H: {class_b}")
  