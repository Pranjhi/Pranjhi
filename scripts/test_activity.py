"""Checks for streak semantics and calendar integrity."""
import datetime as dt
import unittest
from update_activity import streaks, render


def days(counts):
    start = dt.date(2026, 11, 1)
    return [{"date": (start + dt.timedelta(days=i)).isoformat(), "contributionCount": count} for i, count in enumerate(counts)]


class ActivityTests(unittest.TestCase):
    def test_empty_calendar(self):
        self.assertEqual(streaks(days([0, 0, 0])), (0, 0))

    def test_unfinished_today_keeps_yesterday_streak(self):
        self.assertEqual(streaks(days([0, 1, 3, 0])), (2, 2))

    def test_ended_streak_is_not_current(self):
        self.assertEqual(streaks(days([1, 2, 3, 0, 0])), (0, 3))

    def test_current_and_longest_are_distinct(self):
        self.assertEqual(streaks(days([1, 1, 1, 0, 2])), (1, 3))

    def test_missing_dates_are_rejected_before_writing(self):
        broken = days([1, 1, 1])
        del broken[1]
        with self.assertRaises(ValueError):
            render({"days": broken, "repos": [], "updated": "2026-11-03"})

    def test_stale_calendar_is_rejected(self):
        with self.assertRaises(ValueError):
            render({"days": days([1]), "repos": [], "updated": "2026-11-03"})


if __name__ == "__main__":
    unittest.main()
