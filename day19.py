import turtle, random

def race(turts):
    for turt in turts:
        turt.fd(random.randrange(0,50))
    for turt in turts:
        if turt.xcor() > 180:
            return turt




frame = turtle.Screen()
#turtle.listen()
turtle.speed(0)

#frame.screensize(500,400)
frame.setup(500,400)
colors = ["red","orange","yellow","blue","brown","violet"]
y_positions = [-100, -70, -40, -10, 20, 50]
#turtles_racing = [turtle.Turtle(shape='turtle') for color_item in colors]
#turtles_racing = [turtle.Turtle(shape='turtle') for item in colors]
#
#count = 0
#
#for color_item in colors:
#    turtles_racing[count].color(color_item)
#    count += 1
#
#
#coordinate_y_start = -100
#
#for turtle_instance in turtles_racing:
#    turtle_instance.penup()
#    #turtle_instance.color("red")
#    turtle_instance.setpos(-230, coordinate_y_start)
#    coordinate_y_start += 30

turtles_racing = []

for turtle_index in range(0,6):
    turt = turtle.Turtle(shape = "turtle")
    turt.penup()
    turt.color(colors[turtle_index])
    turt.goto(-230, y_positions[turtle_index])
    turtles_racing.append(turt)

#print(winner)

winner = frame.textinput("Question", "Which turtle color will win?").lower()

winning_turtle = None

while winning_turtle is None:
    winning_turtle = race(turtles_racing)
    print(winning_turtle)

print(turtles_racing[turtles_racing.index(winning_turtle)].pencolor())
#frame.onkey(lambda: allez(turtles_racing), "w")
if winner == turtles_racing[turtles_racing.index(winning_turtle)].pencolor():
    print(f"You have won!! You entered {winner} and we've got {turtles_racing[turtles_racing.index(winning_turtle)]}")
else:
    print("Oops!")


turtle.exitonclick()
