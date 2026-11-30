import asyncio
from playwright.async_api import async_playwright

BASE = "./out"

async def main():
    errors = []
    async with async_playwright() as p:
        browser = await p.chromium.launch(executable_path="/opt/pw-browsers/chromium")
        page = await browser.new_page(viewport={"width":1400,"height":900})
        page.on("pageerror", lambda exc: errors.append(str(exc)))
        page.on("console", lambda msg: errors.append(f"[console:{msg.type}] {msg.text}") if msg.type=="error" else None)

        await page.goto(f"file://{BASE}/교우관계_시각화.html")
        await page.set_input_files("#fileInput", f"{BASE}/test_data.xlsx")
        await page.wait_for_timeout(600)
        await page.locator("#roundTabs .tab", has_text="1회차").click()
        await page.wait_for_timeout(1800)
        await page.screenshot(path=f"{BASE}/fix_round1.png")

        # click on 철수 (largest node) - locate via screenshot inspection already known area, but positions vary.
        # find node position by checking hover tooltip loop over grid points (coarse) - instead just click the visibly largest node from screenshot.
        # We'll scan a grid of points and use tooltip text to find '철수'.
        found = None
        for x in range(550, 950, 20):
            for y in range(300, 700, 20):
                await page.mouse.move(x, y)
                await page.wait_for_timeout(10)
                vis = await page.is_visible("#tooltip")
                if vis:
                    txt = await page.text_content("#tooltip")
                    if txt and txt.startswith("철수"):
                        found = (x,y)
                        break
            if found: break
        print("found 철수 at", found)
        if found:
            await page.mouse.click(*found)
            await page.wait_for_timeout(300)
            info_name = await page.inner_html("#infoName")
            info_stat = await page.text_content("#infoStat")
            info_delta = await page.text_content("#infoDelta")
            print("infoName:", info_name)
            print("infoStat:", info_stat)
            print("infoDelta:", info_delta)
            await page.screenshot(path=f"{BASE}/fix_click_cheolsu.png")

        # test play button
        await page.locator("#btnPlay").click()
        await page.wait_for_timeout(2500)
        active_tab = await page.locator("#roundTabs .tab.active").text_content()
        print("after autoplay tick, active round:", active_tab)
        await page.locator("#btnPlay").click()  # stop

        await browser.close()
    print("\n--- errors ---")
    for e in errors: print(e)
    if not errors: print("(none)")

asyncio.run(main())
