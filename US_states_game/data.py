import pandas


state_data = pandas.read_csv("50_states.csv")
state_names = state_data.state.to_list()

