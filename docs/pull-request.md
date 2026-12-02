# PR: Explain >120-minute duration in availability feedback
`fix/duration-feedback` → `main` · Closes #1 · Closes #2

## Problem
A 121-minute request showed the generic "Unavailable — …" sentence (AC6 weak).

## Changes
- `controller.py`: `MAX_MINUTES`, `format_time()`, early "Too long" message in `CampusController.result()` (+13 lines)
- `test_duration_feedback.py`: 7 regression tests (new)
- `README.md`: test command updated
- Not changed: `booking.py`, `catalog.py`, `app.py`, fictional data

## Test evidence
- Before (main 664e03b): 51 + 4 tests OK
- After (90001c5): 58 + 4 tests OK
- New tests on main: 1 FAIL (`test_121_minutes_gets_specific_message`) → the test catches the bug
- Logs: `docs/evidence/*.txt`

## Before / after
| 12:00–14:01 on A101 | message |
|---|---|
| Before | Unavailable — start must be after 09:00, duration 1–120 minutes, room unblocked, with no overlap. |
| After | Too long: 121 minutes requested. Bookings can be at most 120 minutes (2 hours) — choose an end time no later than 14:00. |

## Risks
- `MAX_MINUTES` duplicates the literal 120 in `booking.py:24` (drift risk).
- A blocked room with a >120 min request shows "Too long" (still not available).

Reviewer: please do not approve your own PR; one teammate approval required.
