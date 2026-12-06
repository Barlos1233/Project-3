Date/Time: 12/06/26

Participants: Saran Sukumar, Mason Burrill, Trevor Strong, Carlos Viramontes, Abdalbaset Taher

Notes:
- Sprint goal: finish the catalog and listing management, then check the application, documentation, tests, and Docker setup.
- Completed: US4 Browse lost item listings (2 points, PR #6, merged 12/04), US5 Edit and delete a listing (3 points, PR #13, merged 12/05), and US6 Mark an item as found (2 points, PR #13, merged 12/05).
- Incomplete: none. All 7 planned Sprint 2 points were completed, so all 16 required points (US1-US6) are on dev.
- Points remaining after Sprint 2: 0.
- How the work was accepted: US4 was merged after a change request asked for src/app.py to be restored from the latest dev, the branch to be synced with dev, and the US4 acceptance criteria to be checked against the existing tests. US5 and US6 were reviewed in PR #13: the branch had been built from main and conflicted with dev in 7 files, so dev was merged into it; the review also added a newest-first tie-break for My listings, tests for the database-failure paths, and README status updates. The group leader approved the pull request before it was merged.
- Quality: the suite grew from 37 tests at the end of Sprint 1 to 91 tests when US5 and US6 merged. With the optional stories now on dev, 140 automated tests pass, flake8 is clean, and application-only coverage is about 92% (isolated SQLite database; this does not verify a live Docker/PostgreSQL deployment).
- Optional work merged during this period is tracked as Sprint 3 scope and is not counted toward the 7 Sprint 2 points: US7 search and filter (PR #10), US9 display name (PR #11), US10 pagination (PR #14), US8 listing details (PR #16), and US11 bookmarks (PR #17).
- Carry-over: confirm during the US4 acceptance review that the catalog should require login (it currently redirects signed-out visitors to login), add the Sprint 2 actual points to the burndown chart, and update the final progress report and README test numbers.
