# Smart Campus – Room Availability Checker

Software Engineering, Practice #13 (Team Workflow and Collaboration)
Author: Kerimkul Kurbanbek · 24B031845 · Wednesday 8:00–11:00

A Tkinter desktop app that checks whether a fictional campus room is free.
All rooms and bookings are fictional; the clock is fixed at 09:00 on one day.
Checking availability never creates or changes a booking.

## Setup
- Python 3.10+ with Tkinter (tested with `/opt/anaconda3/bin/python3`).
- No pip dependencies, network access, database, login or secrets.

```sh
git clone <repo-url> && cd practice13-smart-campus
python3 app.py                     # run the GUI
```

## Tests
```sh
python3 -m unittest -v test_final.py test_duration_feedback.py  # logic + controller tests (no display needed)
python3 -m unittest -v test_ui.py             # Tkinter UI test (needs a graphical session)
cd initial && python3 -m unittest -v test_booking.py   # original acceptance suite
```

## Acceptance criteria
- AC1 start time is in the future
- AC2 duration is > 0 and ≤ 120 minutes
- AC3 overlapping bookings are unavailable
- AC4 a blocked room is unavailable
- AC5 the result is clear; bookings remain unchanged
- AC6 invalid inputs show understandable feedback

## Files
| File | Purpose |
|---|---|
| `booking.py` | `can_book` – the booking decision (AC1–AC5) |
| `catalog.py` | immutable fictional rooms and bookings |
| `filters.py` | capacity / equipment filter |
| `controller.py` | time parsing, selection and user-facing messages |
| `app.py` | Tkinter UI |
| `test_final.py`, `test_ui.py`, `initial/` | tests |
| `docs/` | issues, PR, reviews, agent plan, evidence and report |

## Workflow
Issue → branch (`fix/...`) → commits referencing the issue → pull request → human review → merge.
Nobody pushes directly to `main`.
