import sys
from drone import *

ALT = int(sys.argv[1]) if len(sys.argv) > 1 else 10
SIDE = int(sys.argv[2]) if len(sys.argv) > 2 else 20

telemetry()
mode("GUIDED")
arm()
takeoff(ALT)
for n, e in [(SIDE, 0), (SIDE, SIDE), (0, SIDE), (0, 0)]:
    goto(n, e, ALT)
mode("RTL")
