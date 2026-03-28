import turtle
'''
screen=turtle.Screen()
screen.bgcolor("Black")

#Creating Turtle
t=turtle.Turtle()
t.speed(1)
t.width(2)

colors=["red","blue","green","yellow","purple"]
for i in range(200):
    t.color(colors[i%len(colors)])
    t.forward(i*2)
    t.right(59)
t.hideturtle()
turtle.done()


t=turtle.Turtle()
t.speed(3)
t.pensize(10)
colors=["red","blue","green","yellow","purple"]
t.left(90)
for i in range(5):
    t.pencolor(colors[i%len(colors)])
    t.forward(40)

t.forward(100)
t.right(90)
t.circle(-30,180)
t.hideturtle()
turtle.done()
'''
screen=turtle.Screen()
screen.bgcolor("Black")
t=turtle.Turtle()
t.speed(1)
t.pensize(5)
colors=["red","blue","green","yellow","purple"]

for i in range(100):
    t.pencolor(colors[i%len(colors)])
    t.forward(200)
    t.right(144)

t.hideturtle()
turtle.done()