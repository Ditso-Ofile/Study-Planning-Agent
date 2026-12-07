"""Integration tests: Factory + FakeCalendarAdapter + LoggingCalendarDecorator."""

import io
import unittest
from contextlib import redirect_stdout

from adapters.logging_calendar import LoggingCalendarDecorator
from factories.calendar_factory import CalendarAdapterFactory
from ports.calendar_port import CalendarUnavailableError


class CalendarIntegrationTests(unittest.TestCase):
    def test_factory_and_decorator_return_calendar_slots(self):
        output = io.StringIO()
        with redirect_stdout(output):
            calendar = LoggingCalendarDecorator(CalendarAdapterFactory.create("fake", should_fail=False))
            availability = calendar.get_availability()
        self.assertEqual(["Monday 14:00-16:00", "Tuesday 10:00-12:00"], availability)
        self.assertIn("FACTORY -> created FakeCalendarAdapter", output.getvalue())
        self.assertIn("DECORATOR -> calendar call finished with 2 slots", output.getvalue())

    def test_decorator_preserves_calendar_failure(self):
        output = io.StringIO()
        with redirect_stdout(output):
            calendar = LoggingCalendarDecorator(CalendarAdapterFactory.create("fake", should_fail=True))
            with self.assertRaises(CalendarUnavailableError):
                calendar.get_availability()
        self.assertIn("DECORATOR -> calendar call failed", output.getvalue())


if __name__ == "__main__":
    unittest.main()
