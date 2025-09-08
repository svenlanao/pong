from turtle import Turtle



class Paddle(Turtle):
    def __init__(self, paddle_id):
        super().__init__()
        self.shape("square")
        self.shapesize(5, 1)
        self.color("white")
        self.penup()

        if paddle_id == 1:
            self.goto(-350, 0)
        elif paddle_id == 2:
            self.goto(350, 0)
            
    def up(self):
        if self.ycor() < 240:
            self.goto(self.xcor(), self.ycor() + 20)
        
    def down(self):
        if self.ycor() > -240:
            self.goto(self.xcor(), self.ycor() - 20)