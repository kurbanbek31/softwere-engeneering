from dataclasses import dataclass

@dataclass(frozen=True)
class Room:
    id: str
    name: str
    capacity: int
    equipment: tuple[str, ...]
    blocked: bool
    bookings: tuple[tuple[int, int], ...]

NOW = 540  # Fictional same-day clock, fixed at 09:00.
ROOMS = (
    Room("A101", "Seminar Studio", 12, ("Projector", "Whiteboard"), False, ((600,660),)),
    Room("B202", "Computer Lab", 24, ("Computers", "Projector", "Whiteboard"), False, ((720,780),)),
    Room("C303", "Lecture Hall", 80, ("Projector", "Microphone"), False, ((660,720),)),
    Room("D404", "Workshop", 30, ("Whiteboard", "Computers"), True, ()),
)
EQUIPMENT = tuple(sorted({item for room in ROOMS for item in room.equipment}))
