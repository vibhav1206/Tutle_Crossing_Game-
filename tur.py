from turtle import Turtle

class Tur(Turtle) :
    def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.penup()
        self.goto(0,-280)
        self.setheading(90)
        self.color("black")

    def move_up(self):
        self.goto(self.xcor(),self.ycor()+20)

    def move_down(self):
        self.goto(self.xcor(),self.ycor()-20)

    def reached(self):
        self.goto(0,-280)