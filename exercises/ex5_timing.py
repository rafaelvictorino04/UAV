import time
from drone import *

ALT = 10
SIDE = 20

telemetry()
mode("GUIDED")
arm()
takeoff(ALT)
for n, e in [(SIDE, 0), (SIDE, SIDE), (0, SIDE), (0, 0)]:
    t = time.time()
    goto(n, e, ALT)
    dt = time.time() - t
    print(f"Time: {dt:.1f} s, speed: {SIDE / dt:.1f} m/s")
mode("RTL")
