from booking import can_book
from catalog import ROOMS, NOW
from filters import filter_rooms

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
        if can_book(start, end, NOW, room.blocked, room.bookings):
            return "Available — this check does not create a booking."
        return "Unavailable — start must be after 09:00, duration 1–120 minutes, room unblocked, with no overlap."
