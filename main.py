import random
import turtle as t
from turtle import Screen

timmy = t.Turtle()
timmy.up()
timmy.shape("turtle")
t.colormode(255)
number = 200
timmy.teleport(-200, -number)
colors = [(232, 241, 239), (1, 9, 30), (229, 235, 242), (239, 232, 238), (121, 95, 41), (72, 32, 21), (238, 212, 72), (220, 81, 59), (226, 117, 100), (93, 1, 21), (178, 140, 170), (151, 92, 115), (35, 90, 26), (6, 154, 73), (205, 63, 91), (168, 129, 78), (3, 78, 28), (1, 64, 147), (221, 179, 218), (4, 220, 218), (80, 135, 179), (130, 157, 177), (81, 110, 135), (120, 187, 164), (11, 213, 220), (118, 18, 36), (243, 205, 7), (132, 223, 209), (229, 173, 165), (70, 70, 45), (185, 190, 201), (126, 225, 231), (88, 49, 45), (61, 65, 66)]
def make_dots():
    for x in range (10):
        color_choice()
        timmy.dot(size=30)
        timmy.forward(50)

def position():
    global number
    number -= 50
    timmy.teleport(-200, -number)

def color_choice():
    choice = random.choice(colors)
    timmy.color(choice)
for a in range(10):
    position()
    make_dots()

screen = Screen()
screen.exitonclick()