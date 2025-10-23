from turtle import *



def draw_spiral():
    # from turtle import *
    from random import randint
    bgcolor('white')
    x = 1
    speed(100)
    while x < 400:
        r = randint(0, 255)
        g = randint(0, 255)
        b = randint(0, 255)

        colormode(255)
        pencolor(r, g, b)
        fd(10 + x)
        rt(90.991)
        x = x + 2
        fd(10 + x)
        rt(90.991)
        x = x + 2
        fd(10 + x)
        rt(90.991)
        x = x + 2
        fd(10 + x)
        rt(90.991)
        x = x + 2

    exitonclick()

def draw_python():
    import turtle as t
    t.setup(800, 300, 200, 200)
    t.penup()
    t.fd(-150)
    t.pendown()
    t.pensize(25)
    t.pencolor("gold")
    t.seth(0)
    t.fd(40)
    t.seth(90)
    t.fd(40)
    t.fd(-40)
    t.seth(0)
    t.fd(40)
    t.seth(90)
    t.fd(50)
    t.fd(-50)
    t.seth(0)
    t.fd(100)
    t.circle(40, 360)
    t.done()



print("----- Welcome to the drawing system ----")
while True:
    a = input("---- Please select what you want to draw:\n"
              " (1 for python, 2 for spiral， 3 for spiral, 4 for spiral)\n"
              "Your selection is: ")
    try:
        a = eval(a)
        if a == 1:
            draw_python()
        elif a == 2:
            draw_spiral()
        elif a == 3:
            draw_spiral()
        elif a == 4:
            draw_spiral()
        else:
            print("Please input the value in [1,2,3,4]")
    except:
        print("Please input the value in [1,2,3,4]")


