from datetime import date, timedelta

def next_week_dates() -> list[date]:
    today = date.today()

    # Python: Monday=0 ... Sunday=6
    days_until_sunday = (6 - today.weekday()) % 7
    start = today + timedelta(days=days_until_sunday)

    # Sunday to Thursday (5 days)
    return [start + timedelta(days=i) for i in range(5)]


def to_idf_date(day: date) -> str:
    return day.strftime("%d.%m.%Y")