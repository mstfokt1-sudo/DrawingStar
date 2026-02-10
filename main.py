import turtle
'''
scr = turtle.Screen()
turtle_instance = turtle.Turtle()
for i in range(5):
    turtle_instance.forward(100)
    turtle_instance.right(144)
    
'''
turtle_instance = turtle.Turtle()
num_sides = 5
angle = 360.0 / num_sides * 2
side_length = 100

for i in range(num_sides):
    turtle_instance.right(angle)
    turtle_instance.forward(side_length)

turtle.done()


