Date/Time: 12/06/26

Participants: Saran Sukumar, Mason Burrill, Trevor Strong, Carlos Viramontes, Abdalbaset Taher

Notes:
- What went well:
  - All five optional stories (US7-US11, 11 points) were merged into dev, and each came with its own tests: the suite grew from 91 to 140 tests with flake8 clean.
  - Work was split into small branches with one story each, so pull requests were short enough to review. US11 was kept on its own branch on top of US8 instead of being mixed into it.
  - Review and testing found real problems before merge: a stale import block that stopped the first US10 patch from applying after PR #13, and an unstable ordering of listings with the same timestamp, which could repeat or skip a listing across pages. Both were fixed with a test that fails without the fix.
  - Lessons from Sprint 2 were applied: new branches were started from the latest dev and pull requests used dev as the base.
  - Features were tried by hand as well as by tests (seeded demo data, Docker Compose with PostgreSQL), which caught setup mistakes the unit tests cannot see.
- What could be improved:
  - US8, US10, and US11 were all merged on the last day, so the final documentation was updated late and the dev-to-main pull request had to wait for it.
  - Sprint 3 capacity and the exact planning meeting time were never recorded, and the board image in the planning notes is still a placeholder.
  - The bookmark save redirects to the first catalog page and drops the page and filters, and the bookmark routes' database-failure branches are untested.
  - The US4 question (should the catalog require login) was raised in Sprint 2 and is still not confirmed with the instructor.
- Actions for follow-up:
  - Confirm the repository location and branch protection requirements with the instructor.
  - Keep the bookmark redirect and the missing failure-path tests as the first follow-up items if development continues.
  - Finish the team and self evaluation form before the deadline.
  - Run a final docker compose up --build from main after the release merge.

Post-retrospective decision (December 2, 2026): Carlos confirmed that US4
catalog browsing requires login. Signed-out visitors are redirected to
`/login`.
