import math
from drone import *

ALT = 10
RADIUS = 15
POINTS = 12

telemetry()
mode("GUIDED")
arm()
takeoff(ALT)
for i in range(POINTS + 1):
    a = 2 * math.pi * i / POINTS
    goto(round(RADIUS * math.cos(a), 2), round(RADIUS * math.sin(a), 2), ALT)
mode("RTL")
