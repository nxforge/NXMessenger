import flet as ft
from flet_color_pickers import BlockPicker
import platform

import core


def chat_item(page: ft.Page, contact: core.Contact) -> ft.Control:
    name = contact.name
    code = core.pack_addr(contact.addr)

    async def open_chat(e):
        await page.push_route(f"/chat/{code}")

    if name != "": ava = ft.CircleAvatar(content=name[0].upper())
    else: ava = ft.CircleAvatar()

    return ft.Button(
        content=ft.ListTile(
            leading=ava,
            title=ft.Text(name),
            subtitle=ft.Text(code),
        ),
        on_click=open_chat,
        style=ft.ButtonStyle(
            shape=ft.RoundedRectangleBorder(radius=10),
            padding=ft.Padding.all(4)
        ),
    )


def home_view(page: ft.Page, serv: core.Server) -> ft.View:
    my_code = core.pack_addr(serv.get_addr()[0])

    try:
        color = core.read_color()
    except core.NXMCoreError:
        color = ft.Colors.PURPLE

    chats_list = ft.ListView(expand=True, spacing=4, padding=ft.Padding.symmetric(horizontal=12, vertical=0))

    def refresh_chats(e=None):
        chats = core.load_chats()
        chats_list.controls = list()

        for chat in chats:
            cont = core.json2contact(chat)
            if cont == None: continue
            chats_list.controls.append(chat_item(page, cont))

        page.update()

    def refresh_color(e=None):
        try:
            color = core.read_color()
        except core.NXMCoreError:
            color = ft.Colors.PURPLE

        page.theme = ft.Theme(color_scheme_seed=color)
        page.update()

    async def set_to_clipboard(value):
        await ft.Clipboard().set(value)

    name_field = ft.TextField(label="Name", autofocus=True)
    code_field = ft.TextField(label="Code")

    def close_dialog(e=None):
        page.pop_dialog()

    def confirm_add(e=None):
        name = (name_field.value or "").strip()
        code = (code_field.value or "").strip()
        if not name or not code:
            return

        try:
            addr = core.unpack_addr(code)
        except Exception:
            code_field.error_text = "Invalid code"
            code_field.update()
            return

        contact = core.Contact(name, addr)
        try:
            core.add_chat(contact)
        except Exception:
            code_field.error_text = "Failed to save chat"
            code_field.update()
            return

        page.pop_dialog()
        name_field.value = ""
        code_field.value = ""
        code_field.error_text = None
        refresh_chats()

    def set_name(e=None):
        name = (name_field.value or "").strip()
        if not name:
            return
        try:
            core.set_name(name)
        except Exception:
            return

        page.pop_dialog()
        name_field.value = ""
        refresh_chats()

    def open_add_dialog(e):
        name_field.value = ""
        code_field.value = ""
        page.show_dialog(add_dialog)

    def open_name_dialog(e):
        name_field.value = ""
        page.show_dialog(name_dialog)

    def open_about_dialog(e):
        page.show_dialog(about_dialog)

    def open_color_dialog(e):
        page.show_dialog(color_dialog)

    add_dialog = ft.AlertDialog(
        modal=True,
        title=ft.Text("New chat"),
        content=ft.Column(
            tight=True,
            width=300,
            controls=[name_field, code_field],
        ),
        actions=[
            ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    ft.TextButton(f"My Code: {my_code}", action=ft.CopyToClipboard(my_code)),
                    ft.Row(controls=[ft.TextButton("Cancel", on_click=close_dialog), ft.TextButton("OK", on_click=confirm_add)]),
                ]
            )
        ],
    )

    dialog_picker = BlockPicker(
        color=color,
        available_colors=[
            ft.Colors.RED,
            ft.Colors.ORANGE,
            ft.Colors.AMBER,
            ft.Colors.YELLOW,
            ft.Colors.GREEN,
            ft.Colors.TEAL,
            ft.Colors.CYAN,
            ft.Colors.BLUE,
            ft.Colors.INDIGO,
            ft.Colors.PURPLE,
            ft.Colors.PINK,
            ft.Colors.BROWN,
        ],
        on_color_change=lambda e: core.set_color(e.control.color)
    )

    color_dialog = ft.AlertDialog(
        modal=True,
        title=ft.Text("Color"),
        content=dialog_picker,
        actions=[ft.TextButton("OK", on_click=lambda e: (close_dialog(e), refresh_color(e)))],
    )


    name_dialog = ft.AlertDialog(
        modal=True,
        title=ft.Text("Name"),
        content=ft.Column(
            tight=True,
            width=300,
            controls=[name_field],
        ),
        actions=[ft.TextButton("Cancel", on_click=close_dialog), ft.TextButton("OK", on_click=set_name)],
    )

    about_dialog = ft.AlertDialog(
        title=ft.Text("About"),
        content=ft.Column([
            ft.Row(ft.Image(src="icon.png",width=128,height=128), alignment=ft.MainAxisAlignment.CENTER),
            ft.ListTile("NXMessenger", "Simple P2P messenger", on_click=lambda: set_to_clipboard("NXMessenger is simple P2P messenger!")),
            ft.Divider(),
            ft.ListTile("Version", core.__version__, on_click=lambda: set_to_clipboard(core.__version__)),
            ft.ListTile(f"Flet version", ft.__version__, on_click=lambda: set_to_clipboard(ft.__version__)),
            ft.ListTile(f"Python version", platform.python_version(), on_click=lambda: set_to_clipboard(platform.python_version())),
        ], min_width=300, tight=True),
        actions=[ft.TextButton("Dismiss", on_click=close_dialog)],
        scrollable=True
    )

    refresh_chats()
    refresh_color()

    appbar = ft.AppBar(
        title=ft.Row(
            controls=[
                ft.Image(src="icon.png", width=42, height=42),
                ft.Text("NXMessenger"),
            ],
            spacing=10,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        bgcolor=ft.Colors.SURFACE,
        elevation=0,
        elevation_on_scroll=0,
        actions=[
            ft.PopupMenuButton(
                key="popup",
                items=[
                    ft.PopupMenuItem(content="New chat", on_click=open_add_dialog),
                    ft.PopupMenuItem(),
                    ft.PopupMenuItem(content="Set name", on_click=open_name_dialog),
                    ft.PopupMenuItem(content="Set color", on_click=open_color_dialog),
                    ft.PopupMenuItem(),
                    ft.PopupMenuItem(content="About", on_click=open_about_dialog),
                ],
            ),
        ],
    )

    return ft.View(
        route="/",
        floating_action_button=ft.FloatingActionButton(
            icon=ft.Icons.ADD,
            on_click=open_add_dialog,
        ),
        controls=[
            ft.SafeArea(
                expand=True,
                content=ft.Column(
                    expand=True,
                    controls=[
                        appbar,
                        chats_list,
                    ],
                ),
            )
        ],
    )
