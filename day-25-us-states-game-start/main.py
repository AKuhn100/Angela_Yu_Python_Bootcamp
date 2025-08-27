import turtle
import pandas
from score import Score

# Initialize Screen and Background Image
screen = turtle.Screen()
screen.title("U.S. States Game")
image = "blank_states_img.gif"
screen.bgpic(image)

# Load State Data
states_data = pandas.read_csv("50_states.csv")
state_names = states_data.state

# Initialize score and start game loop
correct_guesses = []
while len(correct_guesses) < 50:

    # Collect User Answer
    answer = screen.textinput("Name a U.S. State:", "Try to guess all of the U.S. States one at a time:")
    answer_TC = answer.title()
    print(answer_TC)

    # Check User Guess Against List of State Names
    if answer_TC in state_names.values:
        Score(data=states_data, state=answer_TC)
        correct_guesses.append(answer_TC)

    if answer_TC == "Exit":
        break

# Create List of States for the User to Learn Using List Comprehension
states_to_learn = [n for n in state_names if n not in correct_guesses]
states_to_learn_df = pandas.DataFrame(states_to_learn)
states_to_learn_df.to_csv("states_to_learn.csv")
