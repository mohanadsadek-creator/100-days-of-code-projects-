from turtle import Turtle
from data import *

class State(Turtle):
    def __init__(self, x, y, answer):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.goto(x, y)
        self.write(answer, font=("Arial", 9, "normal"))



