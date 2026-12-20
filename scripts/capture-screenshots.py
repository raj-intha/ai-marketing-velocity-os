"""Capture actual app screenshots using a clean temporary demo workspace.

Run from repository root:
  python -m pip install playwright
  python -m playwright install chromium
  python scripts/capture-screenshots.py
Add --full to capture the running Docker dashboard at 127.0.0.1:8080.
"""
import argparse
import os
from pathlib import Path
import subprocess
import shutil
import sys
import tempfile
import time
from urllib.request import urlopen
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "screenshots"


def wait_http(url):
    for _ in range(60):
        try:
            with urlopen(url, timeout=2):
                return
        except OSError:
            time.sleep(1)
    raise RuntimeError(f"Could not reach {url}")


def capture_desk(browser):
    with tempfile.TemporaryDirectory(prefix="velocity-os-demo-") as data:
        env = {**os.environ, "VOS_DATA": data, "VOS_ORIGIN": "http://127.0.0.1:18787",
               **{f"VOS_{r}": "local" for r in ("CMO", "DIGITAL_MARKETING", "CONTENT", "ANALYST")}}
        # Ensure the demonstration cannot send work to any paid provider.
        for name in ("OPENAI", "ANTHROPIC", "GEMINI", "COMPATIBLE"):
            env.pop(name + "_MODEL", None)
            env.pop(name + "_API_KEY", None)
        proc = subprocess.Popen([sys.executable, str(ROOT / "start.py"), "--port", "18787"], env=env, cwd=ROOT)
        try:
            url = "http://127.0.0.1:18787"
            wait_http(url)
            page = browser.new_page(viewport={"width": 1280, "height": 900}, device_scale_factor=1)
            page.goto(url, wait_until="networkidle")
            page.screenshot(path=str(OUT / "workspace-setup.png"))
            page.get_by_label("Company name", exact=True).fill("Petal & Stem")
            page.get_by_label("Work email", exact=True).fill("demo@example.test")
            page.get_by_label("Password", exact=True).fill("Local-demo-passphrase-123")
            page.get_by_role("button", name="Create workspace", exact=True).click()
            page.locator("#workspace").wait_for(state="visible")
            page.get_by_label("Goal", exact=True).fill("Book 10 qualified demos in 30 days")
            page.get_by_label("Audience", exact=True).fill("Independent florist shop owners")
            page.get_by_label("Product or offer", exact=True).fill("Inventory software for local flower shops")
            page.screenshot(path=str(OUT / "campaign-brief.png"))
            page.get_by_role("button", name="Start agent run").click()
            page.get_by_role("button", name="Approve edited post").wait_for(timeout=30000)
            page.locator("#runs article").first.screenshot(path=str(OUT / "campaign-review.png"))
            page.close()
        finally:
            proc.terminate()
            proc.wait(timeout=10)


def capture_full(browser):
    from uuid import uuid4
    url = "http://127.0.0.1:8080"
    wait_http(url + "/api/health")
    page = browser.new_page(viewport={"width": 1440, "height": 960}, device_scale_factor=1)
    page.goto(url + "/register", wait_until="networkidle")
    page.get_by_label("Your name").fill("Demo User")
    page.get_by_label("Company name", exact=True).fill("Petal & Stem")
    page.get_by_label("Work email", exact=True).fill(f"demo-{uuid4().hex[:8]}@example.com")
    page.get_by_label("Password", exact=True).fill("Local-demo-passphrase-123")
    page.get_by_role("button", name="Create workspace").click()
    page.wait_for_url("**/dashboard", timeout=30000)
    page.get_by_role("heading", name="Overview", exact=True).wait_for(timeout=30000)
    page.screenshot(path=str(OUT / "dashboard.png"))
    page.goto(url + "/ai-tools", wait_until="networkidle")
    page.get_by_text("108 of 108 skills").wait_for(timeout=30000)
    page.screenshot(path=str(OUT / "skills-library.png"))
    page.close()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--full", action="store_true")
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome") if shutil.which("google-chrome") else p.chromium.launch()
        capture_desk(browser)
        if args.full:
            capture_full(browser)
        browser.close()


if __name__ == "__main__":
    main()
