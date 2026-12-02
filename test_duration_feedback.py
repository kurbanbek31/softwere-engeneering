"""Regression tests for Issue #1 / Issue #2: duration feedback (AC2, AC5, AC6)."""
import unittest
from copy import deepcopy

from booking import can_book
from catalog import ROOMS, NOW
from controller import CampusController


def check(start, end, room_id="A101"):
    c = CampusController()
    c.start, c.end = start, end
    return c.select(room_id)


class DurationFeedback(unittest.TestCase):
    def test_121_minutes_gets_specific_message(self):
        msg = check("12:00", "14:01")
        self.assertTrue(msg.startswith("Too long: 121 minutes requested."), msg)
        self.assertIn("at most 120 minutes", msg)
        self.assertIn("no later than 14:00", msg)
        self.assertNotIn("Available —", msg)

    def test_121_minutes_decision_still_rejected(self):
        self.assertIs(can_book(720, 841, NOW, False, ()), False)

    def test_120_minutes_still_available(self):
        self.assertIn("Available —", check("12:00", "14:00"))
        self.assertIs(can_book(720, 840, NOW, False, ()), True)

    def test_0_minutes_still_unavailable(self):
        msg = check("11:00", "11:00")
        self.assertIn("Unavailable", msg)
        self.assertNotIn("Too long", msg)

    def test_overlap_blocked_adjacent_unchanged(self):
        self.assertIn("Unavailable", check("10:30", "11:30"))          # overlaps 10:00-11:00
        self.assertIn("Available —", check("11:00", "12:00"))          # touches end of booking
        self.assertIn("Unavailable", check("11:00", "12:00", "D404"))  # blocked room

    def test_long_request_on_blocked_room_is_never_available(self):
        self.assertNotIn("Available —", check("12:00", "14:01", "D404"))

    def test_bookings_unchanged(self):
        before = deepcopy(ROOMS)
        for start, end in [("11:00", "11:00"), ("12:00", "14:00"), ("12:00", "14:01")]:
            for room in ROOMS:
                check(start, end, room.id)
        self.assertEqual(ROOMS, before)


if __name__ == "__main__":
    unittest.main()
