import turtle

import game
from game import State
from data import *
screen = turtle.Screen()
screen.title("US States Guesser")
image = "blank_states_img.gif"


screen.addshape(image)
turtle.shape(image)
score = 0
guessing = True
correct_guesses = []
missed_states = []
while guessing:
    answer_state = screen.textinput(title=f"{score} out of 50", prompt="another state").title()
    if answer_state == "Exit":
        break
    if answer_state:
        if answer_state in correct_guesses:
            pass
        elif answer_state in state_names:
            xcor = state_data.loc[state_data.state == answer_state, "x"].item()
            ycor = state_data.loc[state_data.state == answer_state, "y"].item()
            state = State(xcor, ycor, answer_state)
            correct_guesses.append(answer_state)
            score += 1
        if score == 50:
            guessing = False




turtle.mainloop()