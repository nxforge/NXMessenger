import flet as ft
import asyncio
import sys
from typing import Optional

def main(page: ft.Page):
    core = None
    home_view = None
    chat_view = None
    serv = None

    try:
        import core
        from home import home_view
        from chat import chat_view

        core.init()
        serv = core.Server()
    except Exception as e:
        err = f"The application could not start.\n{e}"
        print(err, file=sys.stderr)
        sys.exit(1)

    view_task = None

    def route_change(e=None):
        nonlocal view_task

        if view_task and not view_task.done():
            view_task.cancel()
            view_task = None

        route = page.route or "/"
        page.views.clear()
        try:
            page.views.append(home_view(page, serv))
        except Exception:
            page.views.append(ft.View(route="/", controls=[ft.Text("Failed to open home")]))
            page.update()
            return

        if route.startswith("/chat/"):
            code = route.removeprefix("/chat/").strip("/")
            if code:
                try:
                    view, worker = chat_view(page, serv, code)
                    page.views.append(view)
                    view_task = page.run_task(worker)
                except Exception:
                    pass

        page.update()

    async def view_pop(e):
        if len(page.views) > 1:
            page.views.pop()
            await page.push_route(page.views[-1].route)

    async def getting_msg():
        while True:
            try:
                serv.update()
                serv.ping()
            except asyncio.CancelledError:
                raise
            except Exception:
                pass
            await asyncio.sleep(0.1)

    page.title = "NXMessenger"
    page.window.icon = "icon.ico"
    page.window.min_height = 400
    page.window.min_width = 600
    page.on_route_change = route_change
    page.on_view_pop = view_pop

    page.run_task(getting_msg)
    route_change()

if __name__ == "__main__":
    ft.run(main)
