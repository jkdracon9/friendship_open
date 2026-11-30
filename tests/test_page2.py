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

        status_text = await page.text_content("#statusBar")
        print("status:", status_text)
        tabs = await page.locator("#roundTabs .tab").all_text_contents()
        print("round tabs:", tabs)

        await page.wait_for_timeout(1800)  # settle physics
        await page.screenshot(path=f"{BASE}/s1_round3_default.png")

        # go to round 1 explicitly
        await page.locator("#roundTabs .tab", has_text="1회차").click()
        await page.wait_for_timeout(1500)
        insight1 = await page.text_content("#insightBody")
        print("\n--- insight round1 ---\n", insight1)
        await page.screenshot(path=f"{BASE}/s2_round1.png")

        # click on 나윤 node -- need to find it. use search by text via canvas is hard; instead click through nodeAt via JS? not exposed.
        # We'll take screenshot with labels and click approx based on visual. Instead let's go to round2 and check insight (chronic warn)
        await page.locator("#roundTabs .tab", has_text="2회차").click()
        await page.wait_for_timeout(1500)
        insight2 = await page.text_content("#insightBody")
        print("\n--- insight round2 (chronic expected) ---\n", insight2)
        await page.screenshot(path=f"{BASE}/s3_round2.png")

        await browser.close()
    print("\n--- errors ---")
    for e in errors: print(e)
    if not errors: print("(none)")

asyncio.run(main())
