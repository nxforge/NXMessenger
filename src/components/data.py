import json
import os

from components.error import NXMCoreError
from components.type import Message, Address, Contact, json2msg
from components.code import pack_addr, unpack_addr

APP_DATA_PATH = os.getenv("FLET_APP_STORAGE_DATA")

def _base_path() -> str:
    base_path = APP_DATA_PATH or os.path.join(os.path.expanduser("~"), ".nxmessenger")
    return base_path

def init() -> None:
    base_path = _base_path()
    globals()["APP_DATA_PATH"] = base_path
    os.makedirs(base_path, exist_ok=True)

def path(path_name: str):
    return os.path.join(_base_path(), path_name)


def _load_json_list(filepath: str) -> list:
    if not os.path.exists(filepath):
        return []
    try:
        with open(filepath, "r", encoding="utf-8") as file:
            data = json.load(file)
    except (OSError, ValueError, UnicodeDecodeError):
        return []
    if not isinstance(data, list):
        return []
    return data


def save_msg(msg: Message, addr: Address) -> None:
    filename = pack_addr(addr) + ".json"
    filepath = path(filename)
    saves = _load_json_list(filepath)
    saves.append(msg.get_json())
    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(saves, file, ensure_ascii=False)


def save_raw_msg(msg: str, addr: Address) -> None:
    filename = pack_addr(addr) + ".json"
    filepath = path(filename)
    saves = _load_json_list(filepath)
    saves.append(str(msg))
    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(saves, file, ensure_ascii=False)


def load_msg(addr: Address) -> list:
    filename = pack_addr(addr) + ".json"
    filepath = path(filename)
    return _load_json_list(filepath)

def load_chats() -> list:
    filepath = path("chats.json")
    if not os.path.exists(filepath):
        return []
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            chats = json.load(f)
    except (OSError, ValueError, UnicodeDecodeError):
        return []
    if not isinstance(chats, list):
        return []
    return chats

def save_chats(data: list) -> None:
    filepath = path("chats.json")
    try:
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
    except OSError as e:
        raise NXMCoreError(f"save_chats: {e}")

def add_chat(contact: Contact) -> None:
    chats = load_chats()
    contact_json = contact.get_json()
    if contact_json not in chats:
        chats.append(contact_json)
        save_chats(chats)

def set_name(name: str) -> None:
    filepath = path("name.cfg")
    try:
        with open(filepath, "w", encoding="utf-8") as file:
            file.write(name)
    except OSError as e:
        raise NXMCoreError(f"set_name: {e}")

def read_name() -> str:
    filepath = path("name.cfg")
    try:
        with open(filepath, "r", encoding="utf-8") as file:
            return file.read()
    except OSError:
        raise NXMCoreError("read_name: Name is not found")

def set_color(color: str) -> None:
    filepath = path("color.cfg")
    try:
        with open(filepath, "w", encoding="utf-8") as file:
            file.write(color)
    except OSError as e:
        raise NXMCoreError(f"set_color: {e}")

def read_color() -> str:
    filepath = path("color.cfg")
    try:
        with open(filepath, "r", encoding="utf-8") as file:
            return file.read()
    except OSError:
        raise NXMCoreError("read_color: Color is not found")

"""

def remove(self, index):
    chats = load_chats()
    chats.pop(index)
    self.save(chats)

"""


if __name__ == "__main__":
    init()
