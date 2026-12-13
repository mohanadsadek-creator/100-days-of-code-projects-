from turtle import Turtle

class Paddle(Turtle):
    def __init__(self,position):
        super().__init__()
        self.color("white")
        self.shape("square")
        self.penup()
        self.goto(position)
        self.rt(90)
        self.speed("fastest")
        self.shapesize(stretch_len=5)
    def up(self):
        self.fd(-20)

    def down(self):
        self.fd(20)