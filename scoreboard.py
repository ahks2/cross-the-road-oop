from turtle import Turtle
FONT = ("Courier", 24, "normal")


class Scoreboard(Turtle):
    def __init__(self) -> None:
        super().__init__()
        self.score = 0
        self.penup()
        self.color("black")
        self.ht()
        self.goto(200,250)
        self.write(f"level: {self.score}", move=False, align='center', font=FONT)




    def scored(self):
        self.score +=1
        self.clear()
        self.write(f"level: {self.score}", move=False, align='center', font=FONT)
