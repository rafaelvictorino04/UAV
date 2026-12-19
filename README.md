# UAV

Personal project to learn how to control a drone over MAVLink and understand what goes through the link between the drone and the ground station. Everything runs in simulation (ArduPilot SITL, MAVProxy, QGroundControl, pymavlink, Wireshark).

## Goal

Route the telemetry through a VPN (WireGuard) between two machines and see how latency affects the failsafe. Then test MAVLink 2 message signing, which was not enabled in the capture of the first flight.

## Exercises

In [`exercises/`](exercises). To run:

```
sim_vehicle.py -v ArduCopter --out 127.0.0.1:14551
pip3 install pymavlink dpkt
python3 exercises/ex1_square.py
```
