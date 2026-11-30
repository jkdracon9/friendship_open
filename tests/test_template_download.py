import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(executable_path="/opt/pw-browsers/chromium")
        page = await browser.new_page(viewport={"width":1400,"height":900}, accept_downloads=True)

        errors = []
        page.on("pageerror", lambda exc: errors.append(str(exc)))

        await page.goto("file://" + __import__("os").path.abspath(".") + "/out/교우관계_시각화.html")
        await page.wait_for_timeout(300)

        async with page.expect_download() as dl_info:
            await page.click("#btnDownloadTemplate")
        download = await dl_info.value
        print("suggested filename:", download.suggested_filename)
        path = await download.path()
        import os
        print("downloaded size:", os.path.getsize(path))

        with open("./out/학생명단_관계입력.xlsx", "rb") as f:
            original = f.read()
        with open(path, "rb") as f:
            downloaded = f.read()
        print("bytes match original template:", original == downloaded)

        print("errors:", errors)
        await browser.close()

asyncio.run(main())
