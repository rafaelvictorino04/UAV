import time
from drone import *

ALT = 10
SIDE = 20


def interval(msg_id, hz):
    us = int(1e6 / hz) if hz > 0 else -1
    m.mav.command_long_send(
        m.target_system, m.target_component,
        mavutil.mavlink.MAV_CMD_SET_MESSAGE_INTERVAL, 0,
        msg_id, us, 0, 0, 0, 0, 0,
    )


def measure(sec=5):
    count = {}
    end = time.time() + sec
    while time.time() < end:
        msg = m.recv_match(blocking=True, timeout=0.5)
        if msg and msg.get_srcSystem() == m.target_system:
            count[msg.get_type()] = count.get(msg.get_type(), 0) + 1
    print(f"{sum(count.values()) / sec:.1f} messages/s")
    for msg_type, n in sorted(count.items(), key=lambda x: -x[1]):
        print(f"  {msg_type:28s} {n / sec:5.1f}/s")


telemetry(0)
time.sleep(1)
interval(mavutil.mavlink.MAVLINK_MSG_ID_GLOBAL_POSITION_INT, 2)
interval(mavutil.mavlink.MAVLINK_MSG_ID_LOCAL_POSITION_NED, 5)
measure()

mode("GUIDED")
arm()
takeoff(ALT)
for n, e in [(SIDE, 0), (SIDE, SIDE), (0, SIDE), (0, 0)]:
    goto(n, e, ALT)
mode("RTL")
