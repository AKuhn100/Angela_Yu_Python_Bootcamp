import pandas

data = pandas.read_csv("50_states.csv")
print(data)
state = "Texas"

state_data = data[data.state == f"{state}"]
print(state_data)

x_coord = state_data.x
y_coord = state_data.y
print(x_coord)
print(y_coord)