import time
from turtle import Screen,Turtle
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)
screen.listen()    


player = Player()
screen.onkey(player.up, "w")
scoreboard =Scoreboard()
car = CarManager()
game_over = Turtle()
game_over.ht()
game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()

    car.car()
    car.move()

    for cars in car.all_cars:
        if cars.distance(player) < 20:
            game_is_on = False
            
            game_over.write("game over", move=False, align='center',font=("Courier", 50, "bold") )
            break

    if player.ycor()>300:
        car.level_up()
        scoreboard.scored()
        player.start_over()

    


screen.exitonclick()
