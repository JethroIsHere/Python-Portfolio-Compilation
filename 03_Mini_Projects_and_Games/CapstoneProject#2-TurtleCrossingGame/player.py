STARTING_POSITION = (0, -280)
MOVE_DISTANCE = 50
FINISH_LINE_Y = 280

from turtle import Turtle

class Player(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.penup()
        self.goto(STARTING_POSITION[0], STARTING_POSITION[1])
        self.setheading(90)

    def move_forward(self):
        new_y = self.ycor() + MOVE_DISTANCE
        self.goto(STARTING_POSITION[0], new_y)

    def reset(self):
        self.goto(STARTING_POSITION[0], STARTING_POSITION[1])

