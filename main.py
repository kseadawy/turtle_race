import random
import turtle
from turtle import Turtle, Screen

screen = Screen()
screen.colormode(255)
screen.setup(width=400, height=600)

def generate_random_color():
    return (random.randint(0,255), random.randint(0,255), random.randint(0,255))

def generate_turtles():
    tur_pos = -310
    tur_list = []
    for i in range(10):
        t = Turtle()
        t.shape("turtle")
        t.color(generate_random_color())
        t.penup()
        tur_pos += 50
        t.setpos(x=-150, y=tur_pos)
        tur_list.append(t)
    return tur_list






tur_list = generate_turtles()
user_tur = int(turtle.textinput("Turtle Race", "Which turtle will win the race? Enter id: "))

is_race_started = False
if user_tur:
    is_race_started = True

while is_race_started:
    for i in range(len(tur_list)):
        rand_dist = random.randint(1,10)
        tur_list[i].forward(rand_dist)
        if(tur_list[i].pos()[0] >= 200):
            print(f"Turtle {i+1} is the winner")
            if i+1 == user_tur:
                print(f"You win the race!")
            else:
                print(f"You lose!")
            is_race_started = False
            break

screen.exitonclick()