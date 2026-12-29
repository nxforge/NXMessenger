import struct
import socket
import os

from components.error import NXMCoreError
from components.type import Address

STUN_TYPE_REQ = 0x0001
STUN_MAGIC = 0x2112A442
STUN_ID = os.urandom(12)

def send_stun_request(sock: socket.socket, stun_serv: str="stun.l.google.com", stun_port: int=19302) -> None:
    request_data = struct.pack("!HHI12s", STUN_TYPE_REQ, 0x0000, STUN_MAGIC, STUN_ID)
    sock.sendto(request_data, (stun_serv, stun_port))

def parse_stun_addr(data: bytes) -> tuple[str, int]:
    if data is None:
        raise NXMCoreError("get_stun_addr: Data not specified")
    if len(data) < 32:
        raise NXMCoreError("get_stun_addr: Invalid response length")

    x_port, x_ip = struct.unpack("!HI", data[26:32])

    port = x_port ^ (STUN_MAGIC >> 16)
    ip = socket.inet_ntoa(struct.pack("!I", x_ip ^ STUN_MAGIC))

    return Address(ip, port)
