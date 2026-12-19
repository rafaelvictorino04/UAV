from drone import *

ALT = 10
SIDE = 20

telemetry()
mode("GUIDED")
arm()
takeoff(ALT)
for n, e in [(SIDE, 0), (SIDE, SIDE), (0, SIDE), (0, 0)]:
    goto(n, e, ALT)
mode("RTL")
