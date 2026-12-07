"""Factory that hides which concrete calendar adapter is used."""

from adapters.fake_calendar import FakeCalendarAdapter
from ports.calendar_port import CalendarPort


class CalendarAdapterFactory:
    @staticmethod
    def create(provider_name: str, should_fail: bool = False) -> CalendarPort:
        normalized_name = provider_name.strip().lower()
        if normalized_name == "fake":
            print("FACTORY -> created FakeCalendarAdapter")
            return FakeCalendarAdapter(should_fail=should_fail)
        raise ValueError(f"Unsupported calendar provider: {provider_name}")
