import math
import turtle

DT = 0.02           # seconds per update (50 times a second)

x, y = 0.0, 0.0
heading = 0.0       # radians: 0 = facing right, positive = turning left
speed = 100.0       # pixels per second

turn_rate = 0.0      # radians per second
LAG = 0.4            # seconds of lag in the steering

screen = turtle.Screen()
screen.tracer(0)    # turn off automatic screen updates
pen = turtle.Turtle()

KP = 2.5            # steering strength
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
    global x, y, heading, turn_rate

    # the angle from the robot to the target
    desired = math.atan2(target_y - y, target_x - x)
    
    # how far the heading is from desired
    error = desired - heading
    error = math.atan2(math.sin(error), math.cos(error))
    
    # the rate at which the robot should turn
    command = KP * error
    turn_rate += (command - turn_rate) * DT / LAG # simulate lag in the steering
    
    # heading changes by turn_rate over DT seconds
    heading += turn_rate * DT

    # the distance to the target
    distance = math.hypot(target_x - x, target_y - y)
    velocity = min(speed, 2 * distance)  # slow down when close to target
    if distance < 5.0:
        velocity = 0.0  # stop when close enough
        turn_rate = 0.0  # stop turning when close enough
    
    # x changes by the horizontal part of speed, over DT
    x += velocity * math.cos(heading) * DT
    
    # y changes by the vertical part of speed, over DT
    y += velocity * math.sin(heading) * DT

    pen.goto(x, y)
    pen.setheading(math.degrees(heading))
    screen.update()
    screen.ontimer(step, int(DT * 1000))


step()
screen.onclick(set_target) # click anywhere to move the target
screen.mainloop()