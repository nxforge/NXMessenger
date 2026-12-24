import json
import socket
from dataclasses import dataclass
from typing import Any

from components.error import NXMCoreError

@dataclass(frozen=True)
class Address:
    __slots__ = ("ip", "port")

    ip: str
    port: int

    def __post_init__(self) -> None:
        if not (0 <= self.port <= 65535):
            raise NXMCoreError(f"Address: Invalid Port: {self.port}")
        try:
            socket.inet_aton(self.ip)
        except OSError:
            raise NXMCoreError(f"Address: Invalid IPv4: {self.ip}")

    def get(self) -> tuple[str, int]:
        return (self.ip, self.port)

    def get_str(self) -> str:
        return f"{self.ip}:{self.port}"


@dataclass(frozen=True)
class Contact:
    __slots__ = ("name", "addr")

    name: str
    addr: Address

    def get(self) -> tuple[str, tuple[str, int]]:
        return (self.name, self.addr.get())

    def get_json(self) -> str:
        return json.dumps(
            self.get(),
            ensure_ascii=False,
            separators=(",", ":")
        )

MESSAGE_TYPE_TEXT = 1
MESSAGE_TYPE_CONTACT = 2
MESSAGE_TYPE_MEDIA = 4
MESSAGE_TYPE_FILE = 8

@dataclass(frozen=True)
class Message:
    __slots__ = ("type", "src", "time", "bbac")

    type: int
    src: Any
    time: float
    bbac: str

    def get(self) -> tuple[int, Any, float, str]:
        return (self.type, self.src, self.time, self.bbac)

    def get_json(self) -> str:
        return json.dumps(
            self.get(),
            ensure_ascii=False,
            separators=(",", ":")
        )


def json2msg(json_msg: str) -> Message:
    try:
        msg = json.loads(json_msg)
        return Message(*msg)
    except (json.JSONDecodeError, TypeError, ValueError) as e:
        raise NXMCoreError(f"json2msg: {e}")


def json2contact(json_cont: str) -> Contact:
    try:
        name, (ip, port) = json.loads(json_cont)

        try: addr = Address(ip, port)
        except: return

        return Contact(name, addr)
    except (json.JSONDecodeError, TypeError, ValueError) as e:
        #raise NXMCoreError(f"json2contact: {e}")
        return
