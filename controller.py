from booking import can_book
from catalog import ROOMS, NOW
from filters import filter_rooms

MAX_MINUTES = 120  # mirrors the AC2 limit enforced in booking.can_book


def format_time(minutes):
    return f"{minutes // 60:02}:{minutes % 60:02}"

def parse_time(value):
    parts = value.split(":")
    if len(parts) != 2 or any(len(x) != 2 or not x.isascii() or not x.isdigit() for x in parts):
        raise ValueError("Use HH:MM, for example 11:00.")
    hour, minute = map(int, parts)
    if value == "24:00":
        return 1440
    if not 0 <= hour <= 23 or not 0 <= minute <= 59:
        raise ValueError("Time must be between 00:00 and 24:00.")
    return hour * 60 + minute

class CampusController:
    def __init__(self, rooms=ROOMS):
        self.rooms = rooms
        self.matches = rooms
        self.selected = rooms[0] if rooms else None
        self.start, self.end = "11:00", "12:00"

    def apply_filters(self, attendees, equipment):
        self.matches = filter_rooms(self.rooms, attendees, equipment)
        if self.selected not in self.matches:
            self.selected = next(iter(self.matches), None)
        return self.result()

    def select(self, room_id):
        self.selected = next((r for r in self.matches if r.id == room_id), None)
        return self.result()

    def result(self):
        if self.selected is None:
            return "No rooms match. Reduce attendees or required equipment."
        try:
            start, end = parse_time(self.start), parse_time(self.end)
        except ValueError as error:
            return str(error)
        room = self.selected
        # Issue #1: explain an over-long request instead of the generic message.
        # Feedback only — can_book() would reject it anyway, so the decision is unchanged.
        duration = end - start
        if duration > MAX_MINUTES:
            return (f"Too long: {duration} minutes requested. "
                    f"Bookings can be at most {MAX_MINUTES} minutes (2 hours) — "
                    f"choose an end time no later than {format_time(start + MAX_MINUTES)}.")
        if can_book(start, end, NOW, room.blocked, room.bookings):
            return "Available — this check does not create a booking."
        return "Unavailable — start must be after 09:00, duration 1–120 minutes, room unblocked, with no overlap."
