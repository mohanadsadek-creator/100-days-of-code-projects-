from turtle import Turtle, Screen
from paddle import Paddle
from ball import Ball
import time
from score_board import Scoreboard
screen = Screen()
screen.colormode(255)
screen.bgcolor("black")
screen.setup(width=800, height=600)
screen.tracer(0)

paddle = Paddle((350, 0))
second_paddle = Paddle((-350, 0))
scoreboard = Scoreboard()


ball = Ball()

screen.listen()
screen.onkeypress(paddle.up, "Up")
screen.onkeypress(paddle.down, "Down")
screen.onkeypress(second_paddle.up, "w")
screen.onkeypress(second_paddle.down, "s")

game_is_on = True
while game_is_on:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce()

    if ball.distance(paddle) < 50 and ball.xcor() > 320 or ball.distance(second_paddle) < 50 and ball.xcor() < -320:
        ball.bounce_x()


    if ball.xcor() > 380:
        ball.reset_ball()
        scoreboard.l_point()

    if ball.xcor() < -380:
        ball.reset_ball()
        scoreboard.r_point()











screen.exitonclick()
