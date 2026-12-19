import sys
from collections import Counter
import dpkt
from pymavlink.dialects.v20 import ardupilotmega as mav2

if len(sys.argv) != 2:
    sys.exit("usage: python3 ex9_capture.py flight.pcapng")

parsers = {}
msgs = []
nbytes = 0
t0 = t = 0
for ts, buf in dpkt.pcapng.Reader(open(sys.argv[1], "rb")):
    t0 = t0 or ts
    t = ts - t0
    ip = dpkt.loopback.Loopback(buf).data
    if not isinstance(ip, dpkt.ip.IP) or not isinstance(ip.data, dpkt.udp.UDP):
        continue
    u = ip.data
    k = (u.sport, u.dport)
    if k not in parsers:
        parsers[k] = mav2.MAVLink(None)
        parsers[k].robust_parsing = True
    nbytes += len(u.data)
    for msg in parsers[k].parse_buffer(bytes(u.data)) or []:
        if msg.get_type() != "BAD_DATA":
            msgs.append((k, msg))

print(f"Duration: {t:.1f} s, {len(msgs)} MAVLink messages, {nbytes * 8 / t / 1000:.1f} kbit/s")
print("Average size:", round(nbytes / len(msgs)), "bytes + 28 for IP/UDP")
print("Signed:", sum(1 for _, msg in msgs if msg._signed))
print("Sysids sending to the drone:", dict(Counter(msg.get_srcSystem() for _, msg in msgs if msg.get_srcSystem() != 1)))

stream = Counter(k for k, msg in msgs if msg.get_srcSystem() == 1).most_common(1)[0][0]
lost, prev = 0, None
for k, msg in msgs:
    if k == stream:
        if prev is not None:
            lost += (msg.get_seq() - prev - 1) % 256
        prev = msg.get_seq()
print("Lost messages:", lost)

print("Commands sent:")
for k, msg in msgs:
    if msg.get_type() in ("COMMAND_LONG", "SET_POSITION_TARGET_LOCAL_NED", "SET_MODE"):
        print(" ", msg)
