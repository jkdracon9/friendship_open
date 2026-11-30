import asyncio, os
from playwright.async_api import async_playwright

BASE = "./out"

async def main():
    errors = []
    async with async_playwright() as p:
        browser = await p.chromium.launch(executable_path="/opt/pw-browsers/chromium")
        page = await browser.new_page()
        page.on("pageerror", lambda exc: errors.append(str(exc)))
        page.on("console", lambda msg: errors.append(f"[console:{msg.type}] {msg.text}") if msg.type=="error" else None)

        await page.goto(f"file://{BASE}/교우관계_시각화.html")
        await page.wait_for_timeout(300)

        # empty state should show
        empty_visible = await page.is_visible("#empty")
        print("empty state visible before load:", empty_visible)

        # upload file
        await page.set_input_files("#fileInput", f"{BASE}/test_data.xlsx")
        await page.wait_for_timeout(500)

        empty_visible_after = await page.is_visible("#empty")
        filename_text = await page.text_content("#fileName")
        status_text = await page.text_content("#statusBar")
        warn_visible = await page.is_visible("#warnBox")
        warn_text = await page.text_content("#warnBox") if warn_visible else None

        print("empty state visible after load:", empty_visible_after)
        print("file name label:", filename_text)
        print("status bar:", status_text)
        print("warning visible:", warn_visible, "->", warn_text)

        # click a node - find "철수" node position isn't directly known (canvas).
        # Instead click roughly center where nodes cluster after simulation settles.
        await page.wait_for_timeout(1500)  # let physics settle

        # Take screenshot for visual check
        await page.screenshot(path=f"{BASE}/screenshot_loaded.png")

        # test drag: click and drag near center of canvas
        box = await page.eval_on_selector("#cv", "el => { const r = el.getBoundingClientRect(); return {x:r.x, y:r.y, w:r.width, h:r.height}; }")
        cx, cy = box["x"] + box["w"]/2, box["y"] + box["h"]/2
        await page.mouse.move(cx, cy)
        await page.mouse.down()
        await page.mouse.move(cx+80, cy+40, steps=10)
        await page.mouse.up()
        await page.wait_for_timeout(300)
        await page.screenshot(path=f"{BASE}/screenshot_after_drag.png")

        await browser.close()

    print("\n--- console/page errors ---")
    for e in errors:
        print(e)
    if not errors:
        print("(none)")

asyncio.run(main())
