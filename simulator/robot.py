import math
import turtle
import httpx
from concurrent.futures import ThreadPoolExecutor

DT = 0.02           # seconds per update (50 times a second)
x, y = 0.0, 0.0
heading = 0.0       # radians: 0 = facing right, positive = turning left
speed = 100.0       # pixels per second

turn_rate = 0.0     # radians per second
LAG = 0.4           # seconds of lag in the steering

KP = 2.5             # steering strength
target_x, target_y = 200.0, 150.0

API_URL = "http://localhost:8000/telemetry"
battery = 100.0
DRAIN = 0.2        # battery percentage used per pixel travelled
ticks = 0
sender = ThreadPoolExecutor(max_workers=1) 

screen = turtle.Screen()
screen.tracer(0)    # turn off automatic screen updates
pen = turtle.Turtle()

marker = turtle.Turtle(shape="circle")
marker.color("green")
marker.penup()
marker.goto(target_x, target_y)

def set_target(new_x, new_y):
    global target_x, target_y
    target_x, target_y = new_x, new_y
    marker.goto(new_x, new_y)

def send(reading):
    try:
        response = httpx.post(API_URL, json=reading, timeout=2)
        response.raise_for_status()
        print(f"Sent, id {response.json()['data']['id']}: {reading}")
    except httpx.HTTPError as e:
        print(f"Failed to send reading: {e}")

def step():
    global x, y, heading, turn_rate, battery, ticks

    # the angle from the robot to the target
    desired = math.atan2(target_y - y, target_x - x)
    
    # how far the heading is from desired
    error = desired - heading
    error = math.atan2(math.sin(error), math.cos(error))
    
    # the rate at which the robot should turn
    command = KP * error
    turn_rate += (command - turn_rate) * DT / LAG # simulate lag in the steering

    # the distance to the target
    distance = math.hypot(target_x - x, target_y - y)
    velocity = min(speed, 2 * distance)  # slow down when close to target
    if distance < 5.0 or battery <= 0.0:
        velocity = 0.0  # stop when close enough
        turn_rate = 0.0  # stop turning when close enough
    
    # heading changes by turn_rate over DT seconds
    heading += turn_rate * DT
    
    # x changes by the horizontal part of speed, over DT
    x += velocity * math.cos(heading) * DT
    
    # y changes by the vertical part of speed, over DT
    y += velocity * math.sin(heading) * DT

    # battery drains based on distance travelled
    battery -= DRAIN * velocity * DT
    battery = max(0.0, battery)  # don't go below 0

    # send telemetry every second
    ticks += 1
    if ticks % 50 == 0:
        reading = {
            "robot_id": "robot-2",
            "battery": battery,
            "x": x,
            "y": y,
        }
        sender.submit(send, reading)

    pen.goto(x, y)
    pen.setheading(math.degrees(heading))
    screen.update()
    screen.ontimer(step, int(DT * 1000))


step()
screen.onclick(set_target) # click anywhere to move the target
screen.mainloop()