#!/usr/bin/env python3
"""Screenshot the travel section of the local site.
Run with:  uv run --with playwright python scripts/shot_travel.py
"""
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=True)
    page = browser.new_page(viewport={"width": 1280, "height": 900}, device_scale_factor=2)
    page.goto("http://localhost:8000/", wait_until="networkidle", timeout=30000)
    grid = page.locator("#travelGrid")
    grid.scroll_into_view_if_needed()
    page.wait_for_timeout(1800)
    cards = page.locator("#travelGrid .travel-card")
    print("cards:", cards.count())
    for i in range(cards.count()):
        print(" -", cards.nth(i).inner_text().replace("\n", " | "))
    page.locator("#travel").screenshot(path="assets/_check_travel.png")
    print("wrote assets/_check_travel.png")
    browser.close()
