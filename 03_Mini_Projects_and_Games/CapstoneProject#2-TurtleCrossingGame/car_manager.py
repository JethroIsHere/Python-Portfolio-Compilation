COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10
import random
from turtle import Turtle

class CarManager(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.shape("square")
        self.shapesize(1.5, 3)
        self.goto(random.randint(-3000, 3000), random.randint(-240, 250))
        self.color(random.choice(COLORS))

    def move_forward(self, speed):
        new_x = self.xcor() - speed
        self.goto(new_x, self.ycor())

    def reset(self, speed):
        self.goto(280,self.ycor())
        self.move_forward(speed)



