import pandas, csv

squirrel_data = pandas.read_csv("2018_Central_Park_Squirrel_Census_-_Squirrel_Data_20250104.csv")

gray_count = 0
cinnamon_count = 0
black_count = 0

for d in squirrel_data["Primary Fur Color"]:
    if d == "Cinnamon":
        cinnamon_count += 1

# print(cinnamon_count)

for d in squirrel_data["Primary Fur Color"]:
    if d == "Gray":
        gray_count += 1

# print(gray_count)



for d in squirrel_data["Primary Fur Color"]:
    if d == "Black":
        black_count += 1

# print(gray_count)

data_dict = {
    "Fur Color": ["Cinnamon", "Gray", "Black"],
    "Count": [cinnamon_count, gray_count, black_count]
}

data = pandas.DataFrame(data_dict)
print(data)
data.to_csv("squirrel fur color.csv")
