FONT = ("Courier", 24, "normal")
from turtle import Turtle, Screen


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.goto(-290, 260)
        self.level = 1
        self.write(f"Level: {self.level}", font=FONT)

    def add_level(self):
        self.clear()
        self.level += 1
        self.write(f"Level: {self.level}", font=FONT)


    def game_over(self):
        self.penup()
        self.hideturtle()
        self.goto(-50, 0)
        self.write("GAME OVER", font= ("Courier", 15, "bold"))
