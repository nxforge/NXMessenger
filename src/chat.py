import flet as ft
import time
from datetime import datetime
import asyncio
import re

import core

from typing import Optional

def message_item(msg):
    #ft.Row(
    #alignment=ft.MainAxisAlignment.END if is_me else ft.MainAxisAlignment.START,
    #controls=[

    if type(msg) == core.Message:
        if msg.type == core.MESSAGE_TYPE_TEXT:
            return ft.ListTile(
                title=ft.Text(
                        msg.bbac,
                        size=14,
                        weight=ft.FontWeight.W_600,
                        color=ft.Colors.ON_SECONDARY_CONTAINER,
                    ),
                subtitle=ft.Text(msg.src, size=16, selectable=True, color=ft.Colors.ON_SURFACE),
                trailing=ft.Text(datetime.fromtimestamp(msg.time).strftime("%H:%M"), size=14, color=ft.Colors.ON_SURFACE_VARIANT, text_align=ft.TextAlign.CENTER), # %d.%m.%Y\n
            )
        else: pass

    parts = re.findall(r'"([^"]*)"', str(msg))
    prevmsg = " - ".join(parts)

    if prevmsg == "":
        _, _, prevmsg = str(msg).partition('"')

    if prevmsg == "":
        prevmsg = "Error message"

    return ft.ExpansionTile(
        title=ft.Text(str(prevmsg), color=ft.Colors.ON_PRIMARY_CONTAINER, weight=ft.FontWeight.W_600),
        controls=[ft.ListTile(title=ft.Text(str(msg), selectable=True))]
    )

        #bgcolor=ft.Colors.SECONDARY_CONTAINER if is_me else ft.Colors.SURFACE_CONTAINER_HIGH,
        #padding=ft.Padding.symmetric(horizontal=14, vertical=10),
        #border_radius=16,

def chat_view(page: ft.Page, serv: core.Server, code: str) -> ft.View:
    title = "Test"

    num_msg = 0

    try: name = core.read_name()
    except: name = None

    chats = core.load_chats()
    for chat in chats:
        contact = core.json2contact(chat)
        if contact is None:
            continue
        try:
            cont_code = core.pack_addr(contact.addr)
        except Exception:
            continue

        if cont_code == code.strip():
            title = contact.name
            break

    messages = ft.ListView(expand=True, spacing=20, padding=ft.Padding.all(16), auto_scroll=True)

    def send_message(e=None):
        text = (message_field.value or "").strip()

        if not text:
            return

        if name is None or name == "":
            page.show_dialog(guide_dialog)
            return

        try:
            addr = core.unpack_addr(code)
        except Exception:
            return

        try:
            serv.send_to(addr, core.Message(core.MESSAGE_TYPE_TEXT, text, time.time(), name))
        except Exception:
            return

        message_field.value = ""
        update_messages()

    def update_messages(e=None):
        nonlocal num_msg

        try:
            addr = core.unpack_addr(code)
        except Exception:
            return

        try:
            history = core.load_msg(addr)
        except Exception:
            return

        now_msg = []

        for msg in history:
            try:
                decode_msg = core.json2msg(msg)
            except Exception:
                decode_msg = msg

            item = message_item(decode_msg)
            now_msg.append(item)

        if num_msg != len(now_msg):
            num_msg = len(now_msg)
            messages.controls = now_msg
            page.update()

    def close_dialog(e=None):
        page.pop_dialog()

    async def worker():
        try:
            while True:
                update_messages()
                await asyncio.sleep(0.2)
        except asyncio.CancelledError:
            pass
        except Exception:
            pass

    guide_dialog = ft.AlertDialog(
        title=ft.Text("Enter name"),
        content=ft.Text("To send a message, you need to provide a name. To do this:\n 1. Go to the main menu\n 2. Click on the pop-up menu\n 3. Select set name\n 4. Enter your name\nThen try sending your message again."),
        actions=[ft.TextButton("Dismiss", on_click=close_dialog)],
        open=True,
    )


    """# Demo messages (no core)
    for sample in [
        ("NXMessenger", "Chat created. Say hi!", False),
    ]:
        sender, text, is_me = sample
        messages.controls.append(message_item(text=text, is_me=is_me, sender=sender))"""

    message_field = ft.TextField(
        hint_text="Message",
        expand=True,
        multiline=True,
        min_lines=1,
        max_lines=5,
        shift_enter=True,
        border=ft.OutlineInputBorder(border_radius=24, side=ft.BorderSide(color=ft.Colors.TRANSPARENT)),
        bgcolor=ft.Colors.SURFACE_CONTAINER_HIGH,
        autofocus=True
    )

    message_field.on_submit = send_message

    send_button = ft.IconButton(
        icon=ft.Icons.SEND_ROUNDED,
        tooltip="Send",
        on_click=send_message,
        height=48,
        width=48
    )

    async def go_back(e):
        await page.push_route("/")

    appbar = ft.AppBar(
        leading=ft.IconButton(ft.Icons.ARROW_BACK, on_click=go_back),
        title=ft.Text(title),
        bgcolor=ft.Colors.SURFACE,
        elevation=0,
        elevation_on_scroll=0,
    )

    update_messages()

    return ft.View(
        route=f"/chat/{code}",
        controls=[
            ft.SafeArea(
                expand=True,
                content=ft.Column(
                    expand=True,
                    spacing=0,
                    controls=[
                        appbar,
                        ft.Container(content=messages, expand=True),
                        ft.Container(
                            content=ft.Row(
                                controls=[message_field, send_button],
                                vertical_alignment=ft.CrossAxisAlignment.END,
                            ),
                            padding=ft.Padding.symmetric(horizontal=12, vertical=10),
                            #bgcolor=ft.Colors.ON_SURFACE,
                            #border=ft.Border(top=ft.BorderSide(1, ft.Colors.OUTLINE_VARIANT)),

                        ),
                    ],
                ),
            )
        ],
    ), worker
