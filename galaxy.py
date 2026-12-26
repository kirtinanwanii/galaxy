import turtle
import colorsys
import math
import random
import time

random.seed(7)
TILT = 0.45
BATCH = 12       
DELAY = 0.015    
C, S = math.cos(TILT), math.sin(TILT)

screen = turtle.Screen()
screen.setup(900, 600)
screen.bgcolor("#02020a")
screen.colormode(1.0)
screen.tracer(0, 0)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)
t.penup()

count = 0

def draw(size, color, halo=None):
    global count
    if halo:
        t.dot(size + 6, halo)        
    t.dot(size, color)
    count += 1
    if count % BATCH == 0:
        screen.update()
        time.sleep(DELAY)

def glow(h, v=1.0, s=0.7):
    return colorsys.hsv_to_rgb(h % 1, s, v)

def place(x, y):
    y *= 0.55
    t.goto(x * C - y * S, x * S + y * C)

def stars():
    for _ in range(220):
        t.goto(random.randint(-445, 445), random.randint(-295, 295))
        tint = random.choice(["white", "#bcd0ff", "#fff1c9"])
        draw(random.randint(1, 3), tint)

def haze():
    for _ in range(600):
        r = random.gauss(0, 140)
        a = random.uniform(0, 6.283)
        place(r * math.cos(a), r * math.sin(a))
        draw(random.randint(8, 16), glow(0.72, random.uniform(0.06, 0.14), 0.8))

def arms(total):
    for i in range(total):
        d = i / total
        r = 10 + d * 300
        s = 4 + d * 26
        hue = 0.13 - d * 0.55                    
        for k in range(4):
            a = k * math.pi / 2 + d * 5.5
            x = r * math.cos(a) + random.gauss(0, s)
            y = r * math.sin(a) + random.gauss(0, s)
            place(x, y)
            v = random.uniform(0.6, 1)
            draw(random.randint(2, 4), glow(hue, v, 0.3 + d * 0.5),
                 glow(hue, v * 0.25, 0.8))

def lanes():
    for _ in range(1000):
        d = random.uniform(0.1, 1)
        k = random.randint(0, 3)
        a = k * math.pi / 2 + d * 5.5 + 0.22     
        r = 10 + d * 300
        place(r * math.cos(a), r * math.sin(a))
        draw(random.randint(5, 9), (0.01, 0.01, 0.04))

def core():
    for size in range(80, 8, -4):                
        k = 1 - size / 80
        place(0, 0)
        t.dot(size, glow(0.11, 0.2 + k * 0.8, 0.6 - k * 0.5))
        screen.update()
        time.sleep(0.03)
    for _ in range(300):
        r = random.gauss(0, 22)
        a = random.uniform(0, 6.283)
        place(r * math.cos(a), r * math.sin(a))
        draw(random.randint(2, 4), glow(0.11, 1, 0.25))

def flares():
    t.pensize(1)
    for _ in range(14):
        r = random.gauss(0, 170)
        a = random.uniform(0, 6.283)
        place(r * math.cos(a), r * math.sin(a))
        x, y = t.pos()
        L = random.randint(8, 18)
        t.pencolor("#cfd8ff")
        t.pendown()
        t.goto(x - L, y)
        t.goto(x + L, y)
        t.goto(x, y)
        t.goto(x, y - L)
        t.goto(x, y + L)
        t.penup()
        t.goto(x, y)
        draw(4, "white", glow(0.6, 0.3, 0.5))

stars()
haze()
arms(900)
lanes()
core()
flares()
t.goto(0, 0)
t.dot(18, "#fff8e0")
screen.update()
turtle.done()