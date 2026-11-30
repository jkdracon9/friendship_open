import asyncio
from playwright.async_api import async_playwright

FAKE_CSV = """타임스탬프,회차,이름,손소독왕 상,웃음벨 상,시간 순삭 상,준비왕 상,응원왕 상,친절왕 상
2026-09-22 09:00,1회차,김민준,이서연,박지훈,"이서연, 박지훈",최유진,이서연,박지훈
2026-09-22 09:01,1회차,이서연,김민준,최유진,"김민준, 최유진, 박지훈",김민준,최유진,김민준
2026-09-22 09:02,1회차,박지훈,최유진,김민준,"이서연",이서연,김민준,이서연
2026-09-22 09:03,1회차,최유진,이서연,박지훈,"",김민준,박지훈,이서연
2026-09-22 09:04,1회차,정하은,김민준,박지훈,"김민준",최유진,이서연,박지훈
2026-09-22 09:05,1회차,오세훈,이서연,최유진,"",김민준,최유진,김민준
2026-09-22 09:06,1회차,강수아,박지훈,김민준,"오세훈, 정하은",이서연,김민준,이서연
2026-09-22 09:07,1회차,윤도현,이서연,박지훈,"",김민준,박지훈,이서연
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
        await page.wait_for_timeout(1000)
        await page.click("#btnSheetLink")  # close panel

        modes = ["force", "circle", "grid", "popularity", "group"]
        for mode in modes:
            await page.click(f'.layoutBtn[data-mode="{mode}"]')
            await page.wait_for_timeout(1500)  # let it ease into place
            await page.screenshot(path=f"./out/_test_layout_{mode}.png")
            print(mode, "captured")

        # font size slider test
        await page.click('.layoutBtn[data-mode="force"]')
        await page.wait_for_timeout(800)
        await page.eval_on_selector("#fontSizeRange", "el => { el.value = 22; el.dispatchEvent(new Event('input')); }")
        await page.wait_for_timeout(300)
        await page.screenshot(path="./out/_test_fontsize_large.png")

        print("errors:", errors)
        await browser.close()

asyncio.run(main())
