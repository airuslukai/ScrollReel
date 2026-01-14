import flet as ft
import asyncio

async def main(page: ft.Page):
    page.title = "ScrollReel Mobile"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 0
    page.window_width, page.window_height = 400, 800
    
    ACCENT_BLUE = "#38bdf8"
    BG_GRAD = ft.LinearGradient(["#0f172a", "#1e293b"])

    SCROLL_JS = """
    (function() {
        const v = document.querySelector('video');
        if (v) {
            if (v.ended || (v.duration > 0 && v.currentTime >= v.duration - 0.5)) {
                window.scrollBy(0, window.innerHeight);
                return "scrolled";
            }
            return Math.floor(v.duration - v.currentTime);
        }
        return "no_video";
    })();
    """

    status = ft.Text("Ready...", size=14, color=ft.colors.WHITE70)
    user = ft.TextField(label="Username", border_radius=12, prefix_icon=ft.icons.PERSON)
    pw = ft.TextField(label="Password", password=True, border_radius=12, prefix_icon=ft.icons.LOCK)
    delay = ft.Slider(min=0, max=10, divisions=10, label="{value}s")
    wv = ft.WebView("https://www.instagram.com/reels/", expand=True)

    running = False

    async def run_loop(e):
        nonlocal running
        running = True
        btn_start.disabled, btn_stop.disabled = True, False
        page.update()
        while running:
            try:
                res = await wv.run_javascript(SCROLL_JS)
                status.value = f"Status: {res}"
                if res == "scrolled" and delay.value > 0:
                    await asyncio.sleep(delay.value)
                page.update()
                await asyncio.sleep(1)
            except: await asyncio.sleep(2)

    async def stop_loop(e):
        nonlocal running
        running = False
        btn_start.disabled, btn_stop.disabled = False, True
        status.value = "Stopped"
        page.update()

    btn_start = ft.ElevatedButton("START", bgcolor=ACCENT_BLUE, on_click=run_loop, expand=True)
    btn_stop = ft.ElevatedButton("STOP", bgcolor=ft.colors.RED_400, on_click=stop_loop, disabled=True)

    page.add(
        ft.Container(
            content=ft.Column([
                ft.Container(ft.Text("ScrollReel", size=30, weight="bold", color=ACCENT_BLUE), padding=ft.padding.only(top=40, left=20, right=20, bottom=10)),
                ft.Container(
                    content=ft.Column([
                        user, pw, 
                        ft.Text("DELAY (Seconds)", size=12, color=ft.colors.WHITE70),
                        delay, 
                        ft.Row([btn_start, btn_stop], alignment=ft.MainAxisAlignment.CENTER), 
                        status
                    ]), 
                    padding=20, 
                    bgcolor=ft.colors.WHITE10, 
                    border_radius=20,
                    margin=10
                ),
                ft.Container(wv, expand=True, border_radius=20, margin=10)
            ], scroll=ft.ScrollMode.HIDDEN),
            gradient=BG_GRAD, 
            expand=True
        )
    )

if __name__ == "__main__":
    ft.app(target=main)
