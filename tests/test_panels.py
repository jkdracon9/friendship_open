import asyncio
from playwright.async_api import async_playwright

FAKE_CSV = """타임스탬프,회차,이름,손소독왕 상,웃음벨 상,시간 순삭 상,준비왕 상,응원왕 상,친절왕 상
2026-09-22 09:00,1회차,김민준,이서연,박지훈,"이서연, 박지훈",최유진,이서연,박지훈
2026-09-22 09:01,1회차,이서연,김민준,최유진,"김민준, 최유진, 박지훈",김민준,최유진,김민준
2026-09-22 09:02,1회차,박지훈,최유진,김민준,"이서연",이서연,김민준,이서연
2026-09-22 09:03,1회차,최유진,이서연,박지훈,"",김민준,박지훈,이서연
"""

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(executable_path="/opt/pw-browsers/chromium")
        page = await browser.new_page(viewport={"width":1400,"height":900})

        async def handle_route(route):
            if "export?format=csv" in route.request.url:
                await route.fulfill(status=200, content_type="text/csv; charset=utf-8", body=FAKE_CSV)
            else:
                await route.continue_()
        await page.route("**/docs.google.com/**", handle_route)

        errors = []
        page.on("pageerror", lambda exc: errors.append(str(exc)))

        await page.goto("file://" + __import__("os").path.abspath(".") + "/out/교우관계_시각화.html")
        await page.wait_for_timeout(300)
        await page.click("#btnSheetLink")
        await page.fill("#sheetUrlInput", "https://docs.google.com/spreadsheets/d/FAKEID12345/edit#gid=0")
        await page.click("#btnSheetConnect")
        await page.wait_for_timeout(800)
        await page.click("#btnSheetLink")

        # 1) collapse the insight panel
        before_box = await page.eval_on_selector("#insight", "el => el.getBoundingClientRect().height")
        await page.click("#insightToggle")
        await page.wait_for_timeout(200)
        after_box = await page.eval_on_selector("#insight", "el => el.getBoundingClientRect().height")
        print("insight height before/after collapse:", before_box, after_box)
        await page.click("#insightToggle")  # expand again
        await page.wait_for_timeout(200)

        # 2) drag the legend panel
        legend_before = await page.eval_on_selector("#legend", "el => { const r = el.getBoundingClientRect(); return {x:r.left, y:r.top}; }")
        header_box = await page.eval_on_selector("#legendHeader", "el => { const r = el.getBoundingClientRect(); return {x:r.left+r.width/2, y:r.top+r.height/2}; }")
        await page.mouse.move(header_box["x"], header_box["y"])
        await page.mouse.down()
        await page.mouse.move(header_box["x"]+300, header_box["y"]+200, steps=10)
        await page.mouse.up()
        await page.wait_for_timeout(300)
        legend_after = await page.eval_on_selector("#legend", "el => { const r = el.getBoundingClientRect(); return {x:r.left, y:r.top}; }")
        print("legend before/after drag:", legend_before, legend_after)

        stored_pos = await page.evaluate("localStorage.getItem('panelPos_legend')")
        print("stored legend pos:", stored_pos)

        # 3) select a node to open #info, then drag it too
        await page.mouse.click(700, 400)  # likely miss, just ensure no crash; try clicking an actual node via canvas search
        await page.wait_for_timeout(200)

        await page.screenshot(path="./out/_test_panels.png")
        print("errors:", errors)
        await browser.close()

asyncio.run(main())
