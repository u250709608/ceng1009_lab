file = open("studentdata.txt", "r")
for line in file:
    parts = line.split()
    name = parts[0]
    total = 0
    for g in parts[1:]:
        total = total + int(g)
    avg = total / (len(parts) - 1)
    print(name, avg)
file.close()



file = open("studentdata.txt", "r")
for line in file:
    parts = line.split()
    name = parts[0]
    scores = []
    for s in parts[1:]:
        scores.append(int(s))
    print(name, min(scores), max(scores))
file.close()



import turtle

t = turtle.Turtle()
t.speed(0)

file = open("mystery.txt", "r")
for line in file:
    line = line.strip()
    if line == "UP":
        t.penup()
    elif line == "DOWN":
        t.pendown()
    elif line != "":
        x, y = line.split()
        t.goto(float(x), float(y))
file.close()

turtle.done()



file = open("numbers.txt", "w")
for i in range(5):
    num = input("Sayi girin: ")
    file.write(num + "\n")
file.close()

total = 0
file = open("numbers.txt", "r")
for line in file:
    if line.strip() != "":
        total = total + float(line)
file.close()

print("Toplam:", total)



count = 0
file = open("python_text.txt", "r")
for line in file:
    for word in line.split():
        word = word.strip(".,!?")
        if word == "Python":
            count = count + 1
file.close()

print(count)



file = open("students.txt", "r")
names = []
for line in file:
    name = line.strip()
    if name != "":
        names.append(name)
file.close()

names.sort()

file = open("sorted_students.txt", "w")
for name in names:
    file.write(name + "\n")
file.close()



def remove_blank_lines(source, destination):
    src = open(source, "r")
    dst = open(destination, "w")
    for line in src:
        if line.strip() != "":
            dst.write(line)
    src.close()
    dst.close()

remove_blank_lines("messy.txt", "clean.txt")



def filter_even(filename):
    with open(filename, "r") as file:
        for line in file:
            for item in line.split():
                number = int(item)
                if number % 2 == 0:
                    print(number)

filter_even("values.txt")

