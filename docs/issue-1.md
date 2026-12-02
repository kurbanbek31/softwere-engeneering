# Issue #1 — Improve feedback for invalid duration > 120 minutes
Labels: `bug`, `ux`, `AC6` · Owner: Kurbanbek Kerimkul · Status: In progress · Related: #2

**Current behaviour.** Room A101, 12:00–14:01 (121 min) shows the generic
"Unavailable — start must be after 09:00, duration 1–120 minutes, room unblocked, with no overlap."
The user cannot tell which rule failed.

**Steps to reproduce.** `python3 app.py` → keep A101 → Start 12:00, End 14:01.

**Expected behaviour.** A specific message: the requested duration, the 120-minute limit, and the latest valid end time.

**Acceptance criteria**
- [ ] 121 min → "Too long: 121 minutes requested … no later than 14:00."
- [ ] 120 min still Available; 0 min still Unavailable (AC2)
- [ ] `can_book()` and catalog data are not changed (AC5)
- [ ] All existing tests pass
