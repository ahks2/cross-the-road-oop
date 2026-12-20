from turtle import Turtle
import random
import time
COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10


class CarManager:
    def __init__(self) -> None:
        self.all_cars=[]
        self.car_speed = STARTING_MOVE_DISTANCE




    def car(self):
        if random.randint(1, 6) == 1:
            self.new_car = Turtle()
            self.new_car.penup()
            self.new_car.goto(300, random.randint(-25,25)*10)
            self.new_car.setheading(180)
            self.new_car.shape("square")
            self.new_car.color(random.choice(COLORS))
            self.new_car.shapesize(stretch_wid=1, stretch_len=2)
            self.all_cars.append(self.new_car)


    def move(self):
        for car in self.all_cars:
            car.forward(self.car_speed)

    def level_up(self):
        self.car_speed += MOVE_INCREMENT
