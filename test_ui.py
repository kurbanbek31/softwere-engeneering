import tkinter as tk
import unittest
from app import CampusApp

class UIIntegration(unittest.TestCase):
    def test_switch_empty_and_recovery(self):
        root=tk.Tk()
        root.withdraw()
        try:
            app=CampusApp(root)
            root.update()
            self.assertEqual(app.list.size(),4)
            app.list.selection_clear(0,tk.END)
            app.list.selection_set(2)
            app.select()
            self.assertIn("Unavailable",app.feedback.get())
            app.attendees.set("1000")
            root.update()
            self.assertEqual(app.list.size(),0)
            self.assertIn("No rooms match",app.feedback.get())
            app.attendees.set("1")
            root.update()
            self.assertEqual(app.list.size(),4)
        finally:
            root.destroy()

if __name__ == "__main__": unittest.main()
