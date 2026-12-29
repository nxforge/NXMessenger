from components.error import NXMCoreError
from components.type import (
    MESSAGE_TYPE_TEXT,
    MESSAGE_TYPE_CONTACT,
    MESSAGE_TYPE_MEDIA,
    MESSAGE_TYPE_FILE,
    Address,
    Contact,
    Message,
    json2contact,
    json2msg,
)
from components.code import pack_addr, unpack_addr
from components.udp import Server, get_address, send
from components.stun import send_stun_request, parse_stun_addr
from components.data import (
    init,
    path,
    save_msg,
    load_msg,
    load_chats,
    save_chats,
    add_chat,
    set_name,
    read_name,
    set_color,
    read_color
)

__all__ = [
    # --- Error ---
    "NXMCoreError",

    # --- Type ---
    "MESSAGE_TYPE_TEXT",
    "MESSAGE_TYPE_CONTACT",
    "MESSAGE_TYPE_MEDIA",
    "MESSAGE_TYPE_FILE",
    "Address",
    "Contact",
    "Message",
    "json2contact",
    "json2msg",

    # --- Code ---
    "pack_addr",
    "unpack_addr",

    # --- UDP ---
    "get_address",
    "send",
    "Server",

    # --- STUN ---
    "send_stun_request",
    "parse_stun_addr",

    # --- Data ---
    "init",
    "path",
    "save_msg",
    "load_msg",
    "load_chats",
    "save_chats",
    "add_chat",
    "set_name",
    "read_name",
    "set_color",
    "read_color",
]

__version__ = "0.2"
