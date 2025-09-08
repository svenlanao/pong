from turtle import Screen
from paletas import Paddle
from ball import Ball
from score import Scoreboard
import time


screen = Screen()
screen.setup(800, 600)
screen.bgcolor("black")
screen.title("Pong")
screen.tracer(0)         #Quitar animacion de movimiento de paletas

paleta_1 = Paddle(1)
paleta_2 = Paddle(2)
ball = Ball()
scoreboard_1 = Scoreboard(1)
scoreboard_2 = Scoreboard(2)

screen.listen()
screen.onkey(fun=paleta_2.up, key="Up")
screen.onkey(fun=paleta_2.down, key="Down")

screen.onkey(fun=paleta_1.up, key="w")
screen.onkey(fun=paleta_1.down, key="s")

game_on = True
while game_on:
    time.sleep(0.05)
    screen.update()
    ball.move()
    
    #Colisiones con techo y piso
    if ball.ycor() > 290 or ball.ycor() < -290:
        ball.bounce_y()
    
    #Colisiones con paredes derecha e izquierda
    if ball.xcor() > 390:
        scoreboard_1.increase_score()
        ball.reset_position()
        if scoreboard_1.score == 5:
            scoreboard_1.game_over()
            game_on = False
                
    elif ball.xcor() < -390:
        scoreboard_2.increase_score()
        ball.reset_position()
        if scoreboard_2.score == 5:
            scoreboard_2.game_over()
            game_on = False
        
    #Colisiones con paletas
    if ball.distance(paleta_2) < 50 and ball.xcor() > 340 or ball.distance(paleta_1) < 50 and ball.xcor() < -330:
        ball.bounce_x()


screen.exitonclick()