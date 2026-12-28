import socket
import time
import os

import stun

from components.error import NXMCoreError
from components.type import Address, Message, json2msg
from components.data import save_msg, save_raw_msg


def get_address(sock, port=63323) -> list[Address]:
    addr_list = []

    try:
        sock.settimeout(5)
        _, nat = stun.get_nat_type(sock, "0.0.0.0", port, "stun.l.google.com", 19302)
        external_ip = nat.get("ExternalIP")
        external_port = nat.get("ExternalPort")
        if external_ip and external_port:
            addr_list.append(Address(external_ip, int(external_port)))
    except Exception:
        pass

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as temp_sock:
            temp_sock.connect(("8.8.8.8", 80))
            local_ip = temp_sock.getsockname()[0]
            addr_list.append(Address(local_ip, port))
    except Exception:
        pass

    addr_list.append(Address("127.0.0.1", port))

    return addr_list


def send(sock: socket.socket, msg: Message, addr: Address) -> None:
    try:
        sock.sendto(msg.get_json().encode(), addr.get())
    except Exception as e:
        raise NXMCoreError(f"send: {e}")


class Server():
    def __init__(self, port=63323):
        self.SERVER_CLOSED = False
        self.port = port
        self.s = None
        self.my_addrs = [Address("127.0.0.1", port)]
        self.last_ping = time.time()

        try:
            self.s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            self.s.bind(("0.0.0.0", port))
            self.my_addrs = get_address(self.s, port)
            self.s.setblocking(False)
        except NXMCoreError:
            if self.s is not None:
                try:
                    self.s.close()
                except Exception:
                    pass
            raise
        except OSError as e:
            if self.s is not None:
                try:
                    self.s.close()
                except Exception:
                    pass
            raise NXMCoreError(f"Server: Cannot bind socket: {e}")
        except Exception as e:
            if self.s is not None:
                try:
                    self.s.close()
                except Exception:
                    pass
            raise NXMCoreError(f"Server: init failed: {e}")

    def get_addr(self) -> list[Address]:
        return list(self.my_addrs)

    def ping(self) -> None:
        try:
            if time.time() - self.last_ping > 15:
                self.s.sendto(os.urandom(1), ("stun.l.google.com", 19302))
                self.last_ping = time.time()
        except OSError: pass

    def send_to(self, addr: Address, msg: Message) -> None:
        if self.SERVER_CLOSED or self.s is None:
            raise NXMCoreError("Server: send_to: Cannot send a message when the server is closed")
        try:
            send(self.s, msg, addr)
        except Exception:
            raise
        try:
            save_msg(msg, addr)
        except Exception as e:
            raise NXMCoreError(f"Server: send_to: sent but failed to save: {e}")

    def update(self) -> tuple:
        if self.SERVER_CLOSED or self.s is None:
            return (None, None)

        try:
            data, client_addr = self.s.recvfrom(1024)
        except BlockingIOError:
            return (None, None)
        except OSError as e:
            if self.SERVER_CLOSED:
                return (None, None)
            raise NXMCoreError(f"Server: Updating: {e}")

        try:
            raw_msg = data.decode("utf-8")
        except UnicodeDecodeError:
            return (None, None)

        try:
            sender = Address(*client_addr)
        except Exception:
            return (None, None)

        try:
            msg = json2msg(raw_msg)
        except Exception:
            msg = str(raw_msg)

        try:
            if isinstance(msg, Message):
                save_msg(msg, sender)
            else:
                save_raw_msg(msg, sender)
        except Exception:
            return (None, None)

        return (sender, msg)

    def close(self) -> None:
        if self.SERVER_CLOSED:
            return
        self.SERVER_CLOSED = True
        if self.s is not None:
            try:
                self.s.close()
            except Exception:
                pass
