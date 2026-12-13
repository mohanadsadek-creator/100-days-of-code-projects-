from turtle import Turtle
import random
COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5



class CarManager(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("square")
        self.color(random.choice(COLORS))
        self.shapesize(stretch_len=2, stretch_wid=1)
        self.penup()
        self.setheading(180)
        self.rany = random.randint(-250, 250)
        self.goto(280,self.rany)



    def move(self, acceleration):
        self.forward(STARTING_MOVE_DISTANCE + acceleration)




