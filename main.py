import asyncio
from auth.playwright_session import PlaywrightSession

USERNAME = "215918038"
PASSWORD = "Q1w2as34"


async def main():
    session = PlaywrightSession()

    try:
        cookie = await session.get_cookie()
    except Exception:
        print("Session expired or missing — complete MFA in the browser window that opens...")
        cookie = await session.login(USERNAME, PASSWORD)

    print(cookie)


asyncio.run(main()) 