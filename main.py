import time
from turtle import Screen
from tur import Tur
from car import Car
from score import Score
scr =Screen()
scr.setup(600,600)
scr.bgcolor("white")
scr.tracer(0)
scr.listen()

score =Score()
runner = Tur()
scr.onkey(key="Up", fun=runner.move_up)
scr.onkey(key="Down",fun=runner.move_down)
game_on=True
c = Car()
while game_on:
    time.sleep(c.move_speed)
    scr.update()
    c.car_generator()
    c.move()
    for i in c.all_cars:
        if i.distance(runner) < 20 :
            score.loose()
            game_on=False


    if runner.ycor()>280:
        runner.reached()
        score.win()
        c.next_level()





scr.exitonclick()