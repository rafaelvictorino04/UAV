import time
from pymavlink import mavutil

m = mavutil.mavlink_connection("udpin:127.0.0.1:14551")
m.wait_heartbeat()
print("Connected to system", m.target_system)


def telemetry(hz=4):
    m.mav.request_data_stream_send(
        m.target_system, m.target_component, mavutil.mavlink.MAV_DATA_STREAM_ALL, hz, 1 if hz else 0
    )


def is_armed(hb):
    return hb.base_mode & mavutil.mavlink.MAV_MODE_FLAG_SAFETY_ARMED


def mode(name):
    m.set_mode(name)
    while True:
        hb = m.recv_match(type="HEARTBEAT", blocking=True)
        if hb.get_srcSystem() == m.target_system and mavutil.mode_string_v10(hb) == name:
            print("Mode:", name)
            return


def arm():
    for _ in range(30):
        m.arducopter_arm()
        end = time.time() + 2
        while time.time() < end:
            hb = m.recv_match(type="HEARTBEAT", blocking=True, timeout=0.5)
            if hb and hb.get_srcSystem() == m.target_system and is_armed(hb):
                print("Armed")
                return
        print("Waiting for GPS/EKF...")
    raise SystemExit("Could not arm, check PreArm messages in SITL")


def takeoff(alt):
    m.mav.command_long_send(
        m.target_system, m.target_component,
        mavutil.mavlink.MAV_CMD_NAV_TAKEOFF, 0, 0, 0, 0, 0, 0, 0, alt,
    )
    while True:
        h = m.recv_match(type="GLOBAL_POSITION_INT", blocking=True).relative_alt / 1000
        print(f"Altitude: {h:5.1f} m", end="\r")
        if h >= alt * 0.95:
            print()
            return


def goto(north, east, alt):
    m.mav.set_position_target_local_ned_send(
        0, m.target_system, m.target_component,
        mavutil.mavlink.MAV_FRAME_LOCAL_NED,
        0b110111111000,
        north, east, -alt,
        0, 0, 0, 0, 0, 0, 0, 0,
    )
    while True:
        p = m.recv_match(type="LOCAL_POSITION_NED", blocking=True)
        dist = ((p.x - north) ** 2 + (p.y - east) ** 2) ** 0.5
        print(f"{dist:5.1f} m from ({north}, {east})", end="\r")
        if dist < 1:
            print()
            return


def wait_disarm():
    while True:
        hb = m.recv_match(type="HEARTBEAT", blocking=True)
        if hb.get_srcSystem() == m.target_system and not is_armed(hb):
            print("Disarmed")
            return
