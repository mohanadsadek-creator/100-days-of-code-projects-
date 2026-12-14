from turtle import Turtle
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.score = 0
        self.color("white")
        self.penup()
        self.goto(0, 260)
        self.write(f"score = {self.score} ", align="center", font=("Ariel", 12, "normal"))

    def increase_score(self):
        self.clear()
        self.score += 1
        self.write(f"score = {self.score} ", align="center", font=("Ariel", 12, "normal"))

    def game_over(self):
        self.goto(0, 0)
        self.write("Game Over", align="center", font=("Ariel", 12, "normal"))
