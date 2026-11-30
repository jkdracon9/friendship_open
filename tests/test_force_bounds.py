import asyncio
from playwright.async_api import async_playwright

with open("/tmp/fake_big.csv", "r", encoding="utf-8") as f:
    FAKE_CSV = f.read()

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

        # force-directed is default; let physics run for a while so low-popularity
        # nodes drift outward, then check none of them end up above the canvas top
        await page.wait_for_timeout(4000)
        await page.screenshot(path="./out/_test_force_bounds.png")

        # also check the dropdown label text
        opt_text = await page.eval_on_selector("#layoutSelect", "el => el.options[el.selectedIndex].text")
        print("selected option text:", opt_text)

        min_y = await page.evaluate("""
            () => {
              let minTop = Infinity;
              for (const [name, n] of masterNodes) {
                if (n.opacity > 0.5) {
                  const labelTop = n.y - n.r - 20; // approx label position
                  if (labelTop < minTop) minTop = labelTop;
                }
              }
              return minTop;
            }
        """)
        print("min label-top y across all nodes:", min_y)

        print("errors:", errors)
        await browser.close()

asyncio.run(main())
