# © 2026 Ibaad Sidik. Code licensed under MIT; see LICENSE.
"""Record the README images of the app: map_run.avif, charts.webp, app.jpg and reporting.jpg.

Set up once (needs a network connection for the map tiles as well):
    pip install -r docs/requirements-media.txt
    playwright install chromium      # only if Google Chrome is not installed
Run from the repo root:  python -P docs/record_media.py [map] [charts] [app] [reporting]
With no names, all four are recorded.
"""
import functools
import http.server
import io
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from pathlib import Path

from PIL import Image
from playwright.sync_api import Error, sync_playwright

ROOT = Path(__file__).resolve().parent.parent
MEDIA = ROOT / "docs/media"
MAP_END = 175  # minutes after 08:37, when the front has passed Malekhu
MAP_FRAMES, MAP_WORKERS = 240, 4
REPORTING_AT = 275  # minutes after 08:37, 13:12 NPT: three of the six reports are out

# Frames equally spaced along the river. The camera follows a smoothed copy of the route, so bends do not shake it.
# 1.2 is the app's terrain exaggeration.
CAMERA_PATH = """([end, count]) => {
    const { at, bearingAt, camPitch } = recorder, fine = [];
    for (let m = 0; m <= end; m += 0.02) { const r = at(m), b = bearingAt(m) * Math.PI / 180;
        fine.push({ m, km: r[2] / 1000, v: [r[0], r[1], r[4] * 1.2, camPitch(r), Math.sin(b), Math.cos(b)] }); }
    const last = fine.at(-1).km, step = last / (count - 1), knots = [];
    for (let i = 0, j = 0; i < count; i++) { while (j < fine.length - 1 && fine[j].km < i * step) j++; knots.push(fine[j]); }
    const smooth = (km, k, width) => { let sum = 0, total = 0;
        for (const q of knots) { const w = Math.exp(-(((q.km - km) / width) ** 2) / 2); sum += w * q.v[k]; total += w; } return sum / total; };
    return knots.map(({ m, km }) => ({ m, camera: {
        center: [smooth(km, 0, 1.2), smooth(km, 1, 1.2)], elevation: smooth(km, 2, 3), pitch: smooth(km, 3, 4), zoom: 12,
        bearing: Math.atan2(smooth(km, 4, 9), smooth(km, 5, 9)) * 180 / Math.PI } }));
}"""


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


class Server(http.server.ThreadingHTTPServer):
    request_queue_size = 128  # the default of 5 refuses connections when several browsers load at once


def image(png):
    return Image.open(io.BytesIO(png)).convert("RGB")


def app_js(route):
    """Serve app.js with the map and clock reachable from here. The published file is unchanged."""
    text = (ROOT / "web/app.js").read_text(encoding="utf-8")
    route.fulfill(body=text + "\nwindow.recorder = { map, setTime, at, bearingAt, camPitch };\n", content_type="text/javascript")


def launch(p, **options):
    """Google Chrome if it is installed, otherwise the Chromium that Playwright downloads."""
    try:
        return p.chromium.launch(channel="chrome", **options)
    except Error:
        return p.chromium.launch(**options)


@contextmanager
def open_app(url, width, height, scale=1):
    with sync_playwright() as p:
        browser = launch(p, args=["--use-gl=angle", "--ignore-gpu-blocklist"])
        page = browser.new_page(viewport={"width": width, "height": height}, device_scale_factor=scale)
        page.route("**/app.js", app_js)
        page.goto(url)
        page.wait_for_function("window.recorder", timeout=60000)
        settle(page)
        yield page
        browser.close()


def settle(page):
    """Wait until the camera has stopped and every tile is drawn."""
    page.wait_for_timeout(300)
    page.wait_for_function("recorder.map.loaded() && recorder.map.areTilesLoaded() && !recorder.map.isMoving()", timeout=90000)
    page.wait_for_timeout(700)


def save(frames, times, name, quality, **options):
    path = MEDIA / name
    frames[0].save(path, save_all=True, append_images=frames[1:], duration=times, loop=0, quality=quality, **options)
    print(name, frames[0].size, len(frames), "frames", path.stat().st_size // 1024, "KB")


def map_frames(url, worker):
    """Every frame in this worker's share of the route. The clip is the map with the clock and timeline below it."""
    with open_app(url, 1620, 932) as page:
        path = page.evaluate(CAMERA_PATH, [MAP_END, MAP_FRAMES])
        area, bar = page.locator("#map").bounding_box(), page.locator("#bottom .tl").bounding_box()
        area["height"] = bar["y"] + bar["height"] - area["y"]
        page.evaluate("recorder.map.setCenterClampedToGround(false)")
        frames = []
        for frame in path[worker * MAP_FRAMES // MAP_WORKERS:(worker + 1) * MAP_FRAMES // MAP_WORKERS]:
            page.evaluate("f => { recorder.map.jumpTo(f.camera); recorder.setTime(f.m); }", frame)
            page.wait_for_timeout(120)
            page.wait_for_function("recorder.map.loaded() && recorder.map.areTilesLoaded()", timeout=90000)
            frames.append(image(page.screenshot(clip=area)))
        return frames


def record_map(url):
    with ThreadPoolExecutor(MAP_WORKERS) as pool:
        frames = sum(pool.map(functools.partial(map_frames, url), range(MAP_WORKERS)), [])
    save(frames, [1500] + [100] * (len(frames) - 2) + [2500], "map_run.avif", 42, speed=5)


def record_charts(url):
    with open_app(url, 1280, 760, 1.5) as page:
        frames = []
        for chart in ("c-front", "c-profile", "c-area"):
            page.locator(f"[data-c={chart}]").click()
            for k in range(30):
                page.evaluate("m => recorder.setTime(m)", round(k * 380 / 29))
                page.wait_for_timeout(40)
                frames.append(image(page.locator("#bottom").screenshot()))
        save(frames, [1200 if i % 30 == 29 else 110 for i in range(len(frames))], "charts.webp", 82, method=6)


def record_app(url):
    with open_app(url, 1620, 932) as page:
        event = page.locator("#ev li", has_text="Betrawati gauge").first
        event.evaluate("e => (e.querySelector('button') || e).click()")
        page.wait_for_timeout(2000)
        settle(page)
        event.evaluate("""e => { for (const c of [document.querySelector('#events'), document.querySelector('#ev')])
            c.scrollTop += e.getBoundingClientRect().top - c.getBoundingClientRect().top - 30; }""")
        page.wait_for_timeout(500)
        image(page.screenshot()).save(MEDIA / "app.jpg", quality=88)
        print("app.jpg")


def record_reporting(url):
    with open_app(url, 1280, 1500, 2) as page:
        page.locator("[data-tab=reporting]").click()
        page.evaluate("m => recorder.setTime(m)", REPORTING_AT)
        page.wait_for_timeout(2000)
        image(page.locator("#reporting").screenshot()).crop((0, 335, 678, 1510)).save(MEDIA / "reporting.jpg", quality=88)
        print("reporting.jpg")


def main():
    jobs = {"map": record_map, "charts": record_charts, "app": record_app, "reporting": record_reporting}
    names = sys.argv[1:] or list(jobs)
    if unknown := set(names) - set(jobs):
        sys.exit(f"Unknown: {', '.join(sorted(unknown))}. Choose from {', '.join(jobs)}.")
    server = Server(("127.0.0.1", 0), functools.partial(Quiet, directory=ROOT / "web"))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    for name in names:
        jobs[name](f"http://127.0.0.1:{server.server_port}/index.html")


if __name__ == "__main__":
    main()
