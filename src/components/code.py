import base64
import socket
import struct

from components.error import NXMCoreError
from components.type import Address


def pack_addr(address: Address) -> str:
    ip_packed = socket.inet_aton(address.ip)
    raw_bytes = struct.pack("!4sH", ip_packed, address.port)

    return base64.urlsafe_b64encode(raw_bytes).decode("utf-8")


def unpack_addr(address: str) -> Address:
    try:
        raw_bytes = base64.urlsafe_b64decode(address)

        if len(raw_bytes) < 6:
            raise NXMCoreError("unpack_addr: Data too short")

        ip_bytes, port = struct.unpack("!4sH", raw_bytes[:6])
        ip = socket.inet_ntoa(ip_bytes)

        return Address(ip, port)

    except (ValueError, struct.error) as e:
        raise NXMCoreError(f"unpack_addr: {e}")
