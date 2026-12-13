import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard,GameOver




screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)
player = Player()



screen.listen()
screen.onkey(player.move, 'Up')
game_is_on = True
game_loop = 0
cars = []
acceleration = 0
scoreboard = Scoreboard()
while game_is_on:
    time.sleep(0.1)
    screen.update()
    game_loop += 1
    if game_loop % 4 == 0:
        car = CarManager()
        cars.append(car)

    for car in cars:
        car.move(acceleration)
        if player.distance(car) < 20:
            end = GameOver()
            game_is_on = False
    if player.ycor() > 280:
        player.goto(0, -280)
        acceleration += 10
        scoreboard.level_up()

screen.exitonclick()