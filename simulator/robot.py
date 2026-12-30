import math
import turtle

DT = 0.02           # seconds per update (50 times a second)

x, y = 0.0, 0.0
heading = 0.0       # radians: 0 = facing right, positive = turning left
speed = 100.0       # pixels per second
turn_rate = 1.5     # radians per second

screen = turtle.Screen()
screen.tracer(0)    # turn off automatic screen updates
pen = turtle.Turtle()

def step():
    global x, y, heading
    
    # heading changes by turn_rate over DT seconds
    heading += turn_rate * DT
    
    # x changes by the horizontal part of speed, over DT
    x += speed * math.cos(heading) * DT
    
    # y changes by the vertical part of speed, over DT
    y += speed * math.sin(heading) * DT

    pen.goto(x, y)
    pen.setheading(math.degrees(heading))
    screen.update()
    screen.ontimer(step, int(DT * 1000))


step()
screen.mainloop()