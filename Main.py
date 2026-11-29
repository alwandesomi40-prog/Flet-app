import json
import urllib.error
import urllib.request
import flet as ft

API_URL = "https://official-joke-api.appspot.com/random_joke"


def fetch_joke():
    try:
        with urllib.request.urlopen(API_URL, timeout=10) as response:
            data = json.loads(response.read().decode("utf-8"))
            setup = data.get("setup", "No setup found")
            punchline = data.get("punchline", "No punchline found")
            return f"{setup}\n\n{punchline}", False
    except (urllib.error.URLError, TimeoutError, ValueError):
        return "Could not load data. Check your internet connection and tap Refresh.", True


def main(page: ft.Page):
    page.title = "Live Joke Dashboard"
    page.padding = 20

    status_text = ft.Text("Tap Refresh to load a joke.", size=16)
    output_card = ft.Container(
        content=status_text,
        padding=16,
        border_radius=10,
        bgcolor="#F3F4F6",
    )

    def on_refresh(e):
        status_text.value = "Loading..."
        status_text.color = "#111827"
        page.update()

        message, is_error = fetch_joke()
        status_text.value = message
        status_text.color = "#B91C1C" if is_error else "#111827"
        page.update()

    refresh_btn = ft.FilledButton("Refresh", on_click=on_refresh)

    page.add(
        ft.Text("Live Data Dashboard", size=24, weight=ft.FontWeight.BOLD),
        output_card,
        refresh_btn,
    )
    on_refresh(None)


ft.run(main)
