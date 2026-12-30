import math
import turtle

DT = 0.02           # seconds per update (50 times a second)

x, y = 0.0, 0.0
heading = 0.0       # radians: 0 = facing right, positive = turning left
speed = 100.0       # pixels per second

screen = turtle.Screen()
screen.tracer(0)    # turn off automatic screen updates
pen = turtle.Turtle()

KP = 2.0            # steering strength
target_x, target_y = 200.0, 150.0

marker = turtle.Turtle(shape="circle")
marker.color("green")
marker.penup()
marker.goto(target_x, target_y)

def set_target(new_x, new_y):
    global target_x, target_y
    target_x, target_y = new_x, new_y
    marker.goto(new_x, new_y)

def step():
    global x, y, heading

    # the angle from the robot to the target
    desired = math.atan2(target_y - y, target_x - x)
    
    # how far the heading is from desired
    error = desired - heading
    error = math.atan2(math.sin(error), math.cos(error))
    
    # the rate at which the robot should turn
    turn_rate = KP * error
    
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
screen.onclick(set_target) # click anywhere to move the target
screen.mainloop()