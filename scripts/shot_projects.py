#!/usr/bin/env python3
"""Screenshot the Selected projects section of the local site.
Run with:  uv run --with playwright python scripts/shot_projects.py
"""
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=True)
    page = browser.new_page(viewport={"width": 1280, "height": 900}, device_scale_factor=2)
    page.goto("http://localhost:8000/", wait_until="networkidle", timeout=30000)
    grid = page.locator(".projects").first
    grid.scroll_into_view_if_needed()
    page.wait_for_timeout(800)
    # force lazy images to load and wait for every one to decode
    page.evaluate("""() => {
        document.querySelectorAll('.projects img').forEach(i => i.loading = 'eager');
    }""")
    page.wait_for_function(
        """() => [...document.querySelectorAll('.projects img')]
                 .every(i => i.complete && i.naturalWidth > 0)""",
        timeout=30000,
    )
    page.wait_for_timeout(1600)  # let reveal animation finish
    grid.screenshot(path="assets/_check_projects.png")
    print("wrote assets/_check_projects.png")
    browser.close()
