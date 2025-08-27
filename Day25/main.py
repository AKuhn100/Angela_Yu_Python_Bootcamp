import csv

from pandas import Series

# temperatures = []
# with open("weather_data.csv") as file:
#     data = csv.reader(file)
#     for row in data:
#         if row[1] != "temp":
#             temperatures.append(int(row[1]))
#
# print(temperatures)

# import pandas
# from pandas import Series
#
# data = pandas.read_csv("weather_data.csv")
#
# monday = data[data.day == "Monday"]
# print(monday)
# monday_temp_c = monday.temp
# print(monday_temp_c)
#
# def c_to_f(temp_c):
#     temp_f = (temp_c*1.8 + 32)
#     return temp_f
#
# print(c_to_f(monday_temp_c))

# Goal:
#Count number of squirrels with each "Fur Color"

# import pandas
#
# data = pandas.read_csv("2018_Central_Park_Squirrel_Census_-_Squirrel_Data_20250825.csv")
# print(data)
#
# fur_colors = data["Primary Fur Color"]
# print(fur_colors)
#
# gray = 0
# cinnamon = 0
# black = 0
# for color in fur_colors:
#     if color == "Gray":
#         gray += 1
#     elif color == "Cinnamon":
#         cinnamon += 1
#     elif color == "Black":
#         black += 1
#
# print(gray)
# print(cinnamon)
# print(black)

import pandas
from pandas.core.interchange.dataframe_protocol import DataFrame

data = pandas.read_csv("2018_Central_Park_Squirrel_Census_-_Squirrel_Data_20250825.csv")

#Inside data[] collects PFC column, outside data[] compares it to the key value Gray and
# returns an iterable of just the entries with Gray in the Primary Fur Color column

grey_squirrels = data[data["Primary Fur Color"] == "Gray"]
cinnamon_squirrels = data[data["Primary Fur Color"] == "Cinnamon"]
black_squirrels = data[data["Primary Fur Color"] == "Black"]
grey_squirrels_count = len(grey_squirrels)
cinnamon_squirrels_count = len(cinnamon_squirrels)
black_squirrels_count = len(black_squirrels)
print(grey_squirrels_count)
print(cinnamon_squirrels_count)
print(black_squirrels_count)

squirrel_color_dict = {
    "color": ["Gray", "Cinnamon", "Black"],
    "count": [grey_squirrels_count, cinnamon_squirrels_count, black_squirrels_count]
}
print(squirrel_color_dict)

squirrel_color_df = pandas.DataFrame(squirrel_color_dict)
print(squirrel_color_df)

squirrel_color_df.to_csv("squirrel_color_distribution.csv")