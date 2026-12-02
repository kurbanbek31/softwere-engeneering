import unittest
from copy import deepcopy
from initial.test_booking import CASES
from booking import can_book
from catalog import ROOMS
from filters import filter_rooms
from controller import CampusController, parse_time

class Regression(unittest.TestCase):
    pass

def regression(case):
    def test(self):
        _,_,start,end,now,blocked,existing,expected=case
        before=deepcopy(existing)
        self.assertIs(can_book(start,end,now,blocked,existing),expected)
        self.assertEqual(existing,before)
    return test
for case in CASES:
    setattr(Regression,"test_"+case[0],regression(case))

class Features(unittest.TestCase):
    def test_exact_capacity(self): self.assertIn(ROOMS[0],filter_rooms(ROOMS,12))
    def test_insufficient_capacity(self): self.assertNotIn(ROOMS[0],filter_rooms(ROOMS,13))
    def test_all_equipment(self): self.assertEqual([r.id for r in filter_rooms(ROOMS,1,["Computers","Projector"])],["B202"])
    def test_empty(self): self.assertEqual(filter_rooms(ROOMS,1000),())
    def test_blocked(self):
        c=CampusController(); self.assertIn("Unavailable",c.select("D404"))
    def test_room_switch_integration(self):
        c=CampusController(); self.assertIn("Available",c.result()); self.assertIn("Unavailable",c.select("C303")); self.assertIn("Available",c.select("B202"))
    def test_filter_removes_selected(self):
        c=CampusController(); c.apply_filters(20,["Computers","Projector"]); self.assertEqual(c.selected.id,"B202"); self.assertIn("Available",c.result())
    def test_empty_feedback(self):
        c=CampusController(); self.assertIn("No rooms match",c.apply_filters(1000,())); self.assertIsNone(c.selected)
    def test_recovery(self):
        c=CampusController(); c.apply_filters(1000,()); c.apply_filters(1,()); self.assertEqual(c.selected.id,"A101")
    def test_immutable_catalog(self):
        before=deepcopy(ROOMS); c=CampusController(); c.select("D404"); c.apply_filters(20,()); self.assertEqual(ROOMS,before)
    def test_invalid_attendees(self):
        for value in [0,-1,True,1.5,"2"]:
            with self.assertRaises(ValueError): filter_rooms(ROOMS,value)
    def test_bad_time(self):
        for value in ["9:00","25:00","10:60","aa:bb",""]:
            with self.assertRaises(ValueError): parse_time(value)
    def test_day_end(self): self.assertEqual(parse_time("24:00"),1440)
    def test_invalid_time_feedback(self):
        c=CampusController(); c.start="garbage"; self.assertIn("HH:MM",c.result())

if __name__ == "__main__": unittest.main()
