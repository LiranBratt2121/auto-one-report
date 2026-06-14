from dataclasses import dataclass
from datetime import date


@dataclass(slots=True)
class ReportDay:
    day: date
    main_code: str
    secondary_code: str
    note: str = ""