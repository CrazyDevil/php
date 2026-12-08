"""Tiny DNS server for the build check: answers every A query with 127.0.0.1, everything else with no data."""
import socket
import struct
import sys

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind(("127.0.0.1", int(sys.argv[1])))
while True:
    query, client = server.recvfrom(512)
    end = query.index(0, 12) + 5          # name, type, class
    question = query[12:end]
    is_a = struct.unpack("!H", question[-4:-2])[0] == 1
    header = query[:2] + struct.pack("!HHHHH", 0x8180, 1, 1 if is_a else 0, 0, 0)
    answer = b"\xc0\x0c" + struct.pack("!HHIH", 1, 1, 30, 4) + bytes([127, 0, 0, 1]) if is_a else b""
    server.sendto(header + question + answer, client)
