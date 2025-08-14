import random
from turtle import Turtle
COLORS =["red", "blue", "green", "yellow", "purple", "orange", "cyan", "magenta", "gold", "violet"]
class Car():
    def __init__(self):
        self.all_cars=[]
        self.move_speed=0.1

    def car_generator(self):
        if random.randint(1,6)==1:
            new_car =Turtle("square")
            new_car.penup()
            new_car.shapesize(stretch_wid=1, stretch_len=2)
            new_car.color(random.choice(COLORS))
            new_car.goto(300, random.randint(-240, 250))
            new_car.setheading(180)
            self.all_cars.append(new_car)

    def move(self):
        for car in self.all_cars:
            car.forward(10)


    def next_level(self):
        self.move_speed*=0.8


