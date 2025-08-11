with open(file = "data/IRIS.csv", mode="r") as csv_file:
    data = csv_file.readlines()

# for row in data:
#     print(row)

for line in data[1:]:
    text = line.split(sep=",")
    print(text[1:3])