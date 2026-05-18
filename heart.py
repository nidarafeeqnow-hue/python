import turtle 
wn = turtle.Screen()
wn.title("heart shape with text")
wn.bgcolor("white")

pen = turtle.Turtle()
pen.color("red")
pen.pensize(10)
pen.speed(1)

def draw_heart():
    pen.begin_fill()
    pen.left(140)
    pen.forward(180)
    pen.circle(-90,200)
    pen.left(120)
    pen.circle(-90,200)
    pen.forward(180)
    pen.end_fill()

def write_text():
    pen.up()
    pen.setpos(0,50)  # center the text
    pen.down()
    pen.color("black")
    pen.write("nida",align="center" ,font=("Arial",29,"italic","bold"))

#  draw the heart shape
draw_heart()

# write the text inside the heart
write_text()

# hide the turtle and finish
pen.hideturtle()
wn.mainloop()