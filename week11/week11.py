def fizz_buzz(n):
    for i in range(1, n + 1):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)


def digit_sum(n):
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total


def alternate_case(s):
    result = ""
    for i in range(len(s)):
        if i % 2 == 0:
            result += s[i].upper()
        else:
            result += s[i].lower()
    return result


import turtle


def move_to(t, x, y):
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.pendown()


def draw_polygon(t, sides, length):
    angle = 360 / sides
    for _ in range(sides):
        t.forward(length)
        t.left(angle)


screen = turtle.Screen()
screen.bgcolor("lightgreen")

t = turtle.Turtle()
t.pensize(3)
t.speed(0)

shapes = [
    (-150, -30, 3, "red"),
    (-30, -30, 4, "yellow"),
    (90, -30, 5, "blue"),
]

for x, y, sides, color in shapes:
    move_to(t, x, y)
    t.pencolor(color)
    draw_polygon(t, sides, 60)

screen.mainloop()


import turtle


def move_to(t, x, y):
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.pendown()


def filled_square(t, size, color):
    t.fillcolor(color)
    t.begin_fill()
    for _ in range(4):
        t.forward(size)
        t.left(90)
    t.end_fill()


screen = turtle.Screen()
screen.bgcolor("lightgreen")

t = turtle.Turtle()
t.pensize(2)
t.speed(0)

colors = ["red", "blue", "red", "blue", "red"]
start_x = -165
start_y = -25

for i in range(len(colors)):
    move_to(t, start_x + i * 70, start_y)
    filled_square(t, 50, colors[i])

screen.mainloop()



import turtle


def draw_square(t, size):
    for _ in range(4):
        t.forward(size)
        t.left(90)


screen = turtle.Screen()
screen.bgcolor("lightgreen")

t = turtle.Turtle()
t.pensize(2)
t.pencolor("black")
t.speed(0)

for _ in range(12):
    draw_square(t, 80)
    t.left(30)

screen.mainloop()



import turtle


def move_to(t, x, y):
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.pendown()


def draw_one_square(t, size, should_fill):
    t.pencolor("black")
    if should_fill:
        t.fillcolor("black")
        t.begin_fill()
    for _ in range(4):
        t.forward(size)
        t.left(90)
    if should_fill:
        t.end_fill()


screen = turtle.Screen()
screen.bgcolor("lightgreen")

t = turtle.Turtle()
t.pensize(2)
t.speed(0)

size = 40
base_x = -120
base_y = -120

for row in range(6):
    for col in range(6):
        x = base_x + col * size
        y = base_y + row * size
        should_fill = (row + col) % 2 == 0
        move_to(t, x, y)
        draw_one_square(t, size, should_fill)

screen.mainloop()