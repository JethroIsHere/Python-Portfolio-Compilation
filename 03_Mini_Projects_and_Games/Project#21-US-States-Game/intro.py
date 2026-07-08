# with open("weather_data.csv") as file:
#     weather_data = []
#     for r in file.readlines():
#         r.strip()
#         weather_data.append(r)
#     print(weather_data[0])

import csv, pandas
# temperatures =[]
# with open("weather_data.csv") as file:
#     data = csv.reader(file)
#     for row in data:
#         if row[1] == "temp":
#             pass
#         else:
#             temperatures.append(int(row[1]))
# print(temperatures, end="")

data = pandas.read_csv("weather_data.csv")
# print(data["temp"])
# total = 0
# for temp in data["temp"]:
#     total += temp
# ave_temp = total / len(data["temp"])
# print(data["temp"].mean())

# print(data[data.temp == data.temp.max()])
monday = data[data.day == "Monday"]
monday_temp = monday.temp
monday_temp = (monday_temp * (9/5)) + 32
print(monday_temp)