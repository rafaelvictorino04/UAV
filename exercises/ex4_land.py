from drone import *

ALT = 10
SIDE = 20

telemetry()
mode("GUIDED")
arm()
takeoff(ALT)
for n, e in [(SIDE, 0), (SIDE, SIDE), (0, SIDE)]:
    goto(n, e, ALT)
mode("LAND")
wait_disarm()
