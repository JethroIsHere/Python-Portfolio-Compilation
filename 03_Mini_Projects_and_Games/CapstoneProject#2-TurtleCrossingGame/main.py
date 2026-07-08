import time
from turtle import Screen
from player import Player
from car_manager import CarManager, random
from scoreboard import Scoreboard

screen = Screen()
screen.setup(600, 600, 350, 20)
screen.tracer(0)

p = Player()
s = Scoreboard()

cars = []
for c in range(100):
    c = CarManager()
    cars.append(c)


screen.listen()
screen.onkey(p.move_forward, "w")

speed = 5
game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()
    for car in cars:
        car.move_forward(speed)
        if car.xcor() < -3000:
            car.reset(speed)
        if car.distance(p) <= 25:
            s.game_over()
            game_is_on = False
        if p.ycor() > 300:
            s.add_level()
            p.reset()
            speed *= 1.1

screen.exitonclick()