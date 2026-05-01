from turtle import *

turtle = Turtle()

screen = Screen()

screen.bgcolor("black")
turtle.pencolor("white")
turtle.width(5)
turtle.speed(2)

# In both codes, the turtle must move 100, and they use the same loop, but not the same amount of times. The triangle uses a higher amount than the square in direction, though.

def square(length = 100):
    for i in range(4):
        turtle.forward(length)
        turtle.right(90)
def triangle(length = 100):
    for i in range(3):
        turtle.forward(length)
        turtle.left(120)
def house(length = 100):
    square(length)
    triangle(length)
    
house()
turtle.penup()
turtle.forward(200)
turtle.pendown()
house(150)
   

input()