def filter_rooms(rooms, attendees, required=()):
    if type(attendees) is not int or attendees < 1:
        raise ValueError("Attendees must be a positive integer.")
    return tuple(r for r in rooms if r.capacity >= attendees and set(required).issubset(r.equipment))
