"""Decorator that logs calendar calls without changing their result."""

from ports.calendar_port import CalendarPort


class LoggingCalendarDecorator(CalendarPort):
    def __init__(self, wrapped_calendar: CalendarPort):
        self.wrapped_calendar = wrapped_calendar

    def get_availability(self):
        print("DECORATOR -> calendar call started")
        try:
            availability = self.wrapped_calendar.get_availability()
        except Exception:
            print("DECORATOR -> calendar call failed")
            # Re-raise unchanged so the orchestrator can move to Failed.
            raise
        print(f"DECORATOR -> calendar call finished with {len(availability)} slots")
        return availability
