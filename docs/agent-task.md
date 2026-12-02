# Background-agent task (hypothetical) — Issue #2
**Goal.** Add a regression test proving a 121-minute request is rejected with the "Too long" message.

**Allowed files:** `test_duration_feedback.py` (create/edit). Read-only: `booking.py`, `controller.py`, `catalog.py`, `initial/`.
**Allowed commands:** `git checkout -b agent/issue-2-121min-test`, `git diff`, `git commit`, `python3 -m unittest -v test_final.py test_duration_feedback.py`.
**Runtime / sandbox:** isolated container, Python 3.10+ stdlib only, no network, no package install, 15-minute limit, fictional catalog only.
**Forbidden:** secrets or `.env`, production data or hosts, deploy, push to / merge into `main`, editing `booking.py` or `catalog.py`, force-push, disabling tests.
**Must return:** branch name, `git diff`, full test log, PR description (problem, files, evidence, risks) linked to #2.
**Human gate:** a teammate reviews the PR, re-runs tests locally, approves; only a human merges.
**Rollback:** close the PR and delete the branch; if merged, `git revert <merge-commit>` via a new PR.
