Date/Time: 12/06/26

Participants: Saran Sukumar, Mason Burrill, Trevor Strong, Carlos Viramontes, Abdalbaset Taher

Notes:
- Sprint goal: implement, review, and accept the five optional stories (US7-US11, 11 points) on top of the finished required stories.
- Completed: US7 Search and filter listings (2 points, PR #10, merged 12/03), US9 Update my display name (2 points, PR #11, merged 12/04), US10 Browse listings across pages (2 points, PR #14, merged 12/06), US8 View an individual listing (2 points, PR #16, merged 12/06), and US11 Save and manage bookmarked listings (3 points, PR #17, merged 12/06).
- Incomplete: none. All 11 optional points are on dev. The 16 required points (US1-US6) were already complete after Sprint 2, so the project has 0 points remaining.
- How the work was accepted: each story was reviewed in its pull request before it was merged into dev. US10 was approved by the group leader. US8 and US11 were reviewed by Abdalbaset; US11 was built on top of US8, so it was merged after it. US7 and US9 were implemented on feature branches earlier and integrated through their pull requests without double-counting their points.
- Quality: the suite grew from 91 tests at the end of Sprint 2 to 140 tests with every optional story on dev (US7 58, US9 76, US10 127, US8 131, US11 136, plus follow-up tests). Flake8 is clean and application-only coverage is about 92% (isolated SQLite database; this does not verify a live Docker/PostgreSQL deployment). Docker Compose with PostgreSQL was exercised by hand for US8, US9, US10, and US11.
- Demo: pagination was checked in the browser with 25 seeded listings (page links, filters preserved across pages, invalid page number, page past the end, and a search with no matches).
- Known follow-ups (not blocking): saving a bookmark redirects to the first catalog page and loses the current page and filters; the database-failure branches of the bookmark routes have no tests.
- Post-review decision (December 2, 2026): Carlos confirmed that US4 catalog browsing requires login. Signed-out visitors are redirected to `/login`.
