import sys; sys.path.insert(0, ".")
from controller import CampusController
c = CampusController()
for start, end, label in [("11:00","11:00","0 min"),("12:00","14:00","120 min"),("12:00","14:01","121 min"),("10:30","11:30","overlap A101 10:00-11:00"),("11:00","12:00","adjacent A101")]:
    c.start, c.end = start, end
    print(f"A101 {start}-{end} ({label}): {c.result()}")
c.start, c.end = "11:00","12:00"; print(f"D404 11:00-12:00 (blocked): {c.select('D404')}")
