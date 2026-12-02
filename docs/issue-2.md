# Issue #2 — Add regression test for a 121-minute request
Labels: `test`, `AC2` · Owner: Kurbanbek Kerimkul (reviewer: teammate) · Status: In progress · Blocked by / related: #1

**Problem.** No test checks the *message* shown for an over-long request, so it can silently regress.

**Acceptance criteria**
- [ ] Test for 0, 120 and 121 minutes (message + decision)
- [ ] Retest overlap, blocked room, adjacent interval
- [ ] Assert bookings in `catalog.ROOMS` are unchanged
- [ ] New test fails on `main` and passes on the fix branch
