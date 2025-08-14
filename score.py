from turtle import Turtle


class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.goto(-250,250)
        self.hideturtle()
        self.color("black")
        self.level=0
        self.update()

    def update(self):
        self.clear()
        self.write(f"Level: {self.level}", align="center" ,font=("Arial", 24, "normal"))

    def win(self):
        self.level+=1
        self.update()

    def loose(self):
        self.home()
        self.write("GAME OVER !!", align="center" ,font=("Arial", 24, "normal"))
