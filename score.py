from turtle import Turtle

class Scoreboard(Turtle):
    def __init__(self, score_id):
        super().__init__()
        self.score = 0
        self.score_id = score_id
        self.penup()
        self.hideturtle()
        self.shapesize(1, 1)
        self.color("white")
        
        if score_id == 1:
            self.goto(-100, 260)
        elif score_id == 2:
            self.goto(100, 260)
        
        self.update_score()
        
    def update_score(self):
        self.clear()
        self.write(f"{self.score}", align="center", font=("Arial", 16, "normal"))
            
    def increase_score(self):
        self.score += 1
        self.update_score()
    
    def game_over(self):
        self.goto(0, 0)
        self.write(f"Player {self.score_id} WINS!!!!", align="center", font=("Arial", 24, "normal"))