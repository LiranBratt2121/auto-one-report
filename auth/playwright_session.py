import os
from playwright.async_api import async_playwright

SESSION_FILE = os.path.join(os.path.dirname(__file__), "session_state.json")


class PlaywrightSession:
    LOGIN_URL = "https://one.prat.idf.il"

    def __init__(self, headless: bool = True):
        self.headless = headless

    async def get_cookie(self) -> str:
        """Load saved session and return AppCookie, or raise if session expired/missing."""
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=self.headless)
            context = await browser.new_context(storage_state=SESSION_FILE)
            page = await context.new_page()
            await page.goto(self.LOGIN_URL)
            await page.wait_for_url("**one.prat.idf.il/**", timeout=10000)
            cookies = await context.cookies()
            await browser.close()
        for c in cookies:
            if c["name"] == "AppCookie":
                return c["value"]
        raise RuntimeError("AppCookie not found — session may have expired")

    async def login(self, username: str, password: str) -> str:
        """Interactive login with MFA. Saves session to disk afterward."""
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=False)
            context = await browser.new_context()
            page = await context.new_page()

            await page.goto(self.LOGIN_URL)
            await page.fill("input[name='tz']", username)

            async with context.expect_page() as new_page_info:
                await page.get_by_role("button", name="כניסה").click()

            ms_page = await new_page_info.value
            await ms_page.wait_for_url("**login.microsoftonline.com/**")
            await ms_page.wait_for_selector("input[type='password']")
            await ms_page.fill("input[type='password']", password)
            await ms_page.get_by_role("button", name="Sign in").click()
            input()
            # After MFA the Microsoft tab closes and the original page redirects to IDF
            print("Complete MFA in the browser (text/call), the script will continue automatically...")
            await page.wait_for_url("**one.prat.idf.il/**", timeout=300000)
            await page.wait_for_load_state("networkidle")

            await context.storage_state(path=SESSION_FILE)
            print(f"Session saved to {SESSION_FILE}")

            cookies = await context.cookies()
            await browser.close()

        print("Available cookies:", [c["name"] for c in cookies])
        for c in cookies:
            if c["name"] == "AppCookie":
                return c["value"]
        raise RuntimeError("AppCookie not found after login")