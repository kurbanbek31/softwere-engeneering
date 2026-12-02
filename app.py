import tkinter as tk
from tkinter import ttk
from catalog import EQUIPMENT
from controller import CampusController

class CampusApp:
    def __init__(self, root):
        self.model = CampusController()
        root.title("Smart Campus • Room Finder")
        root.geometry("850x620")
        root.minsize(480, 480)
        root.columnconfigure(0, weight=1)
        root.rowconfigure(0, weight=1)
        frame = ttk.Frame(root, padding=24)
        frame.grid(sticky="nsew")
        frame.columnconfigure(0, weight=1)
        ttk.Label(frame, text="SMART CAMPUS", font=("Helvetica", 24, "bold")).grid(sticky="w")
        ttk.Label(frame, text="Fictional rooms • Fixed clock 09:00 • Same-day checks only").grid(sticky="w", pady=(0,20))
        ttk.Label(frame, text="Attendees").grid(sticky="w")
        self.attendees = tk.StringVar(value="1")
        entry = ttk.Entry(frame, textvariable=self.attendees)
        entry.grid(sticky="ew")
        self.equipment = {e: tk.BooleanVar() for e in EQUIPMENT}
        options = ttk.Frame(frame)
        options.grid(sticky="ew", pady=10)
        for i,(name,var) in enumerate(self.equipment.items()):
            ttk.Checkbutton(options, text=name, variable=var, command=self.refresh).grid(row=i//2,column=i%2,sticky="w",padx=8)
        self.list = tk.Listbox(frame, height=5, exportselection=False)
        self.list.grid(sticky="nsew", pady=10)
        frame.rowconfigure(5, weight=1)
        self.list.bind("<<ListboxSelect>>", self.select)
        self.details = tk.StringVar()
        ttk.Label(frame,textvariable=self.details,wraplength=420).grid(sticky="w")
        times = ttk.Frame(frame)
        times.grid(sticky="ew",pady=12)
        self.start, self.end = tk.StringVar(value="11:00"), tk.StringVar(value="12:00")
        for i,(label,var) in enumerate((("Start HH:MM",self.start),("End HH:MM",self.end))):
            ttk.Label(times,text=label).grid(row=0,column=i,sticky="w")
            ttk.Entry(times,textvariable=var,width=16).grid(row=1,column=i,padx=(0,15))
            var.trace_add("write", lambda *_: self.show_result())
        ttk.Button(frame,text="Check availability",command=self.show_result).grid(sticky="w")
        self.feedback=tk.StringVar()
        self.feedback_label=ttk.Label(frame,textvariable=self.feedback,wraplength=420,font=("Helvetica",12,"bold"))
        self.feedback_label.grid(sticky="ew",pady=15)
        frame.bind("<Configure>",lambda e:self.feedback_label.configure(wraplength=max(200,e.width-48)))
        self.attendees.trace_add("write",lambda *_:self.refresh())
        self.refresh()

    def refresh(self):
        try:
            self.model.apply_filters(int(self.attendees.get()),[e for e,v in self.equipment.items() if v.get()])
        except ValueError:
            self.list.delete(0,tk.END)
            self.model.matches=()
            self.model.selected=None
            self.details.set("")
            self.feedback.set("Attendees must be a positive integer.")
            return
        self.list.delete(0,tk.END)
        for i,r in enumerate(self.model.matches):
            self.list.insert(tk.END,f"{r.id} · {r.name} · {r.capacity} seats" + (" · BLOCKED" if r.blocked else ""))
            if r == self.model.selected:self.list.selection_set(i)
        self.show_result()

    def select(self,event=None):
        indices=self.list.curselection()
        if indices:self.model.select(self.model.matches[indices[0]].id)
        self.show_result()

    def show_result(self):
        self.model.start,self.model.end=self.start.get(),self.end.get()
        r=self.model.selected
        if r:
            bookings=", ".join(f"{a//60:02}:{a%60:02}–{b//60:02}:{b%60:02}" for a,b in r.bookings) or "None"
            self.details.set(f"Equipment: {', '.join(r.equipment)}. Bookings: {bookings}.")
        else:self.details.set("")
        self.feedback.set(self.model.result())

if __name__ == "__main__":
    root=tk.Tk()
    CampusApp(root)
    root.mainloop()
