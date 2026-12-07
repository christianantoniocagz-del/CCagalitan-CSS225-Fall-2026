# Christian Antonio Cagalitan
# November 22, 2026
# Problem 5: Use the following chunk of code as a base to produce the image shown below.

import turtle

# Function to draw a square using the turtle and the given size
def drawSquare(t, sz):
    for i in range(4):
        t.forward(sz)
        t.left(90)


# Create the turtle screen
wn = turtle.Screen()

# Create the turtle and set its drawing color to blue
turdle = turtle.Turtle()
turdle.color("blue")

# Draw five squares, making each square smaller than the last
for i in range(5):
    size = 180 - (i * 36)

    # Move the turtle to the starting position of each square
    turdle.penup()
    turdle.goto(-90 + (i * 18), -90 + (i * 18))
    turdle.pendown()

    # Call the function to draw the square
    drawSquare(turdle, size)

# Keep the drawing window open until clicked
wn.exitonclick()
