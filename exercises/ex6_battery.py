from drone import *

ALT = 10
SIDE = 20

telemetry()
mode("GUIDED")
arm()
takeoff(ALT)
for n, e in [(SIDE, 0), (SIDE, SIDE), (0, SIDE), (0, 0)]:
    bat = m.recv_match(type="SYS_STATUS", blocking=True).battery_remaining
    if bat < 30:
        print("Low battery:", bat, "%")
        break
    goto(n, e, ALT)
mode("RTL")
