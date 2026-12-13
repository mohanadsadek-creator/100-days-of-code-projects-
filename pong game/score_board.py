from turtle import Turtle

class Boundary(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.hideturtle()
        self.color("white")
        self.goto(0,330)
        self.rt(90)
        for i in range(16):
            self.pendown()
            self.forward(20)
            self.penup()
            self.forward(20)

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.l_score = 0
        self.r_score = 0
        self.update_score()

    def update_score(self):
        self.goto(-100,200)
        self.write(self.l_score, align="center", font=("Courier", 80, "normal") )
        self.goto(100,200)
        self.write(self.r_score, align="center", font=("Courier", 80, "normal") )

    def l_point(self):
        self.l_score += 1
        self.clear()
        self.update_score()
    def r_point(self):
        self.r_score += 1
        self.clear()
        self.update_score()

