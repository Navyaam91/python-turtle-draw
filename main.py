from turtle import Turtle,Screen
tim=Turtle()
tim.shape("turtle")
tim.color("blue")
screen = Screen()

def move():
    tim.forward(100)
def left():
    newheading=tim.heading()+10
    tim.setheading(newheading)
def right():
    newheading = tim.heading() - 10
    tim.setheading(newheading)
def backward():
    tim.backward(100)

screen.listen()
screen.onkey(move,"space")
screen.onkey(left,"a")
screen.onkey(right,"s")
screen.onkey(backward,"x")

screen.exitonclick()