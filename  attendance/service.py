from client import OneAttendanceClient
from constants import (
    IN_BASE,
    OUT_OF_SERVICE,
)
from dates import (
    next_week_dates,
    to_idf_date,
)


async def fill_next_week(
    client: OneAttendanceClient,
):

    for index, day in enumerate(next_week_dates()):

        code = (
            IN_BASE
            if index < 5
            else OUT_OF_SERVICE
        )

        result = await client.insert_future_report(
            date_str=to_idf_date(day),
            main_code=code,
            secondary_code=code,
        )

        print(day, result)