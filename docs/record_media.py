# © 2026 Ibaad Sidik. Code licensed under MIT; see LICENSE.
"""Record the README images of the app: map_run.webp, charts.webp, app.jpg and reporting.jpg.

Needs Google Chrome, a network connection for the map tiles, and:  pip install playwright pillow
Run from the repo root:  python -P docs/record_media.py [map] [charts] [app] [reporting]
With no names, all four are recorded.
"""
import functools
import http.server
import io
import sys
import threading
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
MEDIA = ROOT / "docs/media"
# Fixed camera views: start and end in minutes after 08:37, then zoom. Only the flood changes within a view, which keeps the file small.
VIEWS = [(0, 5, 11.5), (5, 13, 11.9), (13, 27, 11.9), (27, 45, 11.9), (45, 71, 11.9), (71, 113, 11.9), (113, 175, 11.9)]
STEPS = 13  # frames per view
REPORTING_AT = 275  # minutes after 08:37, 13:12 NPT: three of the six reports are out


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def image(png):
    return Image.open(io.BytesIO(png)).convert("RGB")


def app_js(route):
    """Serve app.js with the map and clock reachable from here. The published file is unchanged."""
    text = (ROOT / "web/app.js").read_text(encoding="utf-8")
    route.fulfill(body=text + "\nwindow.recorder = { map, setTime, at, bearingAt, camPitch };\n", content_type="text/javascript")


def open_app(browser, url, width, height, scale=1):
    page = browser.new_page(viewport={"width": width, "height": height}, device_scale_factor=scale)
    page.route("**/app.js", app_js)
    page.goto(url)
    page.wait_for_function("window.recorder", timeout=60000)
    settle(page)
    return page


def settle(page):
    """Wait until the camera has stopped and every tile is drawn."""
    page.wait_for_timeout(300)
    page.wait_for_function("recorder.map.loaded() && recorder.map.areTilesLoaded() && !recorder.map.isMoving()", timeout=90000)
    page.wait_for_timeout(700)


def save(frames, times, name, quality):
    path = MEDIA / name
    frames[0].save(path, save_all=True, append_images=frames[1:], duration=times, loop=0, quality=quality, method=6)
    print(name, frames[0].size, len(frames), "frames", path.stat().st_size // 1024, "KB")


def record_map(browser, url):
    page = open_app(browser, url, 1620, 932)
    frames, times = [], []
    for start, end, zoom in VIEWS:
        page.evaluate("""([a, b, zoom]) => { const { map, at, bearingAt, camPitch } = recorder, p = at(a), q = at(b), m = at((a + b) / 2);
            map.jumpTo({ center: [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2], zoom, pitch: camPitch(m, 50), bearing: bearingAt((a + b) / 2) }); }""", [start, end, zoom])
        settle(page)
        for k in range(STEPS):
            page.evaluate("m => recorder.setTime(m)", start + (end - start) * k / (STEPS - 1))
            page.wait_for_timeout(150)
            if k == 0:
                settle(page)
            frames.append(image(page.locator("#map").screenshot()))
            times.append(900 if k in (0, STEPS - 1) else 160)
    times[-1] = 2500
    save(frames, times, "map_run.webp", 82)
    page.close()


def record_charts(browser, url):
    page = open_app(browser, url, 1280, 760, 1.5)
    frames = []
    for chart in ("c-front", "c-profile", "c-area"):
        page.locator(f"[data-c={chart}]").click()
        for k in range(30):
            page.evaluate("m => recorder.setTime(m)", round(k * 380 / 29))
            page.wait_for_timeout(40)
            frames.append(image(page.locator("#bottom").screenshot()))
    save(frames, [1200 if i % 30 == 29 else 110 for i in range(len(frames))], "charts.webp", 82)
    page.close()


def record_app(browser, url):
    page = open_app(browser, url, 1620, 932)
    event = page.locator("#ev li", has_text="Betrawati gauge").first
    event.evaluate("e => (e.querySelector('button') || e).click()")
    page.wait_for_timeout(2000)
    settle(page)
    event.evaluate("""e => { for (const c of [document.querySelector('#events'), document.querySelector('#ev')])
        c.scrollTop += e.getBoundingClientRect().top - c.getBoundingClientRect().top - 30; }""")
    page.wait_for_timeout(500)
    image(page.screenshot()).save(MEDIA / "app.jpg", quality=88)
    print("app.jpg")
    page.close()


def record_reporting(browser, url):
    page = open_app(browser, url, 1280, 1500, 2)
    page.locator("[data-tab=reporting]").click()
    page.evaluate("m => recorder.setTime(m)", REPORTING_AT)
    page.wait_for_timeout(2000)
    image(page.locator("#reporting").screenshot()).crop((0, 335, 678, 1510)).save(MEDIA / "reporting.jpg", quality=88)
    print("reporting.jpg")
    page.close()


def main():
    jobs = {"map": record_map, "charts": record_charts, "app": record_app, "reporting": record_reporting}
    names = sys.argv[1:] or list(jobs)
    if unknown := set(names) - set(jobs):
        sys.exit(f"Unknown: {', '.join(sorted(unknown))}. Choose from {', '.join(jobs)}.")
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=ROOT / "web"))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome", args=["--use-gl=angle", "--ignore-gpu-blocklist"])
        for name in names:
            jobs[name](browser, f"http://127.0.0.1:{server.server_port}/index.html")
        browser.close()


if __name__ == "__main__":
    main()
