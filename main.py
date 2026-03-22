from turtle import Screen
from paddle import Paddle
from ball import Ball
from score import Score
import time as t

screen = Screen()
r_paddle= Paddle((350,0))
l_paddle= Paddle((-350,0))
score = Score()
ball = Ball()

screen.bgcolor("black")
screen.title("Pong")
screen.setup(800,600)
screen.tracer(0)
screen.listen()
screen.onkey(fun=r_paddle.go_up, key="Up")
screen.onkey(fun=r_paddle.go_down, key="Down")
screen.onkey(fun=l_paddle.go_up, key="w")
screen.onkey(fun=l_paddle.go_down, key="s")

game_is_on = True
while game_is_on:
    t.sleep(ball.move_speed)
    screen.update()
    ball.move()

    #Detect collision with wall
    if ball.ycor() > 280 or ball.ycor() < -280 :
        ball.bounce_y()

    #Detect collision with paddles
    if ball.distance(r_paddle) < 50 and ball.xcor()  > 320 or ball.distance(l_paddle) < 50 and ball.xcor() < -320 :
        ball.bounce_x()
        ball.speed("fastest")

    # Detect if the ball goes out r paddle
    if ball.xcor() > 380 :
        ball.reset_position()
        score.l_point()

    #Detect if the ball goes out l paddle
    if ball.xcor() < -380:
        ball.reset_position()
        score.r_point()


screen.exitonclick()
