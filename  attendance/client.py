import httpx
from typing import Any
from constants import (
    BASE_URL,
    GET_FUTURE_REPORT,
    INSERT_FUTURE_REPORT,
)


class OneAttendanceClient:
    def __init__(
        self,
        app_cookie: str,
        timeout: float = 30.0,
    ):
        self._client = httpx.AsyncClient(
            base_url=BASE_URL,
            timeout=timeout,
            headers={
                "accept": "application/json, text/plain, */*",
                "origin": "https://one.prat.idf.il",
                "user-agent": "Mozilla/5.0",
            },
            cookies={
                "AppCookie": app_cookie,
            },
        )

    async def __aenter__(self):
        return self

    async def __aexit__(self, *_):
        await self._client.aclose()

    async def get_future_report(self, month: int, year: int) -> dict[str, Any]:
        response = await self._client.post(
            GET_FUTURE_REPORT,

            json={
                "month": month,
                "year": year,
            },
        )

        response.raise_for_status()

        return response.json()

    async def insert_future_report(self, *, date_str: str, main_code: str, secondary_code: str, note: str = "") -> dict[str, Any]:
        response = await self._client.post(
            INSERT_FUTURE_REPORT,
            files={
                "MainCode": (None, main_code),
                "SecondaryCode": (None, secondary_code),
                "Note": (None, note),
                "FutureReportDate": (None, date_str),
            },
        )

        response.raise_for_status()

        try:
            return response.json()
        except Exception:
            return {"raw": response.text}