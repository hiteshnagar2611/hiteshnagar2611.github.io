#!/usr/bin/env python3
"""Screenshot ClinView for embedding on the homepage.
Run with:  uv run --with playwright python scripts/shot_clinview.py
Uses the system Google Chrome (channel='chrome'), no browser download needed.
"""
from playwright.sync_api import sync_playwright

URL = "https://hiteshnagar2611.github.io/ClinView/"
OUT = "assets/clinview.png"

with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=True)
    page = browser.new_page(viewport={"width": 1440, "height": 960}, device_scale_factor=2)
    page.goto(URL, wait_until="networkidle", timeout=60000)

    # load a gene so the 3D structure + variants are visible
    page.fill("#geneInput", "TP53")
    page.click("#searchBtn")

    try:
        page.wait_for_function(
            """() => {
                 const vl = document.querySelector('#variantList');
                 const sb = document.querySelector('#structBadge');
                 return (vl && vl.children.length > 0) || (sb && sb.textContent.trim().length > 0);
               }""",
            timeout=60000,
        )
    except Exception as e:
        print("warn: wait condition not met:", e)

    page.wait_for_timeout(9000)  # let 3Dmol paint the structure
    page.screenshot(path=OUT)
    print("status:", page.text_content("#status"))
    print("wrote", OUT)
    browser.close()
