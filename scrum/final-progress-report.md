# Progress Report - Campus Lost & Found

Status: Final report as of December 6, 2026. All eleven user stories (US1-US6
required, US7-US11 optional) are merged into `dev`.

## Sprint summaries

### Sprint 1

- Goal: Provide registration, login/logout, and lost-item listing creation.
- Completed: US1, US2, and US3, totaling 9 points (PRs
  [#2](https://github.com/Barlos1233/Project-3/pull/2),
  [#3](https://github.com/Barlos1233/Project-3/pull/3), and
  [#5](https://github.com/Barlos1233/Project-3/pull/5)).
- Automated check: 37 tests passed, with approximately 92% application-only
  coverage, using an isolated SQLite database.
- Remaining after the sprint: 7 points (US4, US5, US6).
- Planning evidence: Mason and Carlos discussed story ownership and the
  branch workflow in Teams on November 30, 6:01-6:21 PM. The
  [planning notes](sprint_1/planning.md) link to the screenshot. No separate
  formal planning meeting is confirmed.

### Sprint 2

- Goal: Finish the catalog and listing management, then verify the
  application and prepare the submission.
- Completed: US4 (PR #6, 2 points), US5 (PR #13, 3 points), and US6 (PR #13,
  2 points), totaling 7 points. No required work is left: 0 points remain.
- Quality: 91 tests when US5 and US6 merged.
- Planning coordination: Carlos and Saran discussed the next work in Teams
  on December 2, 11:40 AM-12:09 PM. Sprint dates and capacity were not
  recorded in the planning notes.
- Notes: [review](sprint_2/review.md), [retrospective](sprint_2/retrospective.md),
  and [daily scrums](sprint_2/daily_scrums.md).

### Sprint 3

- Goal: Implement, review, and accept the five optional stories.
- Completed: US7 (PR #10, 2 points), US9 (PR #11, 2), US10 (PR #14, 2),
  US8 (PR #16, 2), and US11 (PR #17, 3), totaling 11 points. These are
  tracked separately from the 16-point required baseline.
- Quality: 140 tests pass, Flake8 is clean, and application-only coverage is
  approximately 92%.
- Notes: [planning](sprint_3/planning.md), [review](sprint_3/review.md),
  [retrospective](sprint_3/retrospective.md), and
  [daily scrums](sprint_3/daily_scrums.md).

## User story status

| Story | Status | Evidence / notes |
| --- | --- | --- |
| US1: Register an account | Complete | PR #2; registration tests pass. |
| US2: Log in and log out | Complete | PR #3; login/logout tests pass. |
| US3: Create a lost item listing | Complete | PR #5; listing tests pass. |
| US4: Browse lost item listings | Complete | PR #6; tests cover fields, Lost/Found status, newest-first order, empty state, and login protection. Carlos confirmed on December 2 that catalog browsing requires login. |
| US5: Edit and delete a listing | Complete | PR #13; owner-only edit and delete, with tests for other users and database failures. |
| US6: Mark an item as found | Complete | PR #13; tests cover marking found, repeating it, and other users. |
| US7: Search and filter listings | Complete (optional) | PR #10; `test_catalog_filters.py`. |
| US8: View an individual listing | Complete (optional) | PR #16; `test_listing_detail.py`. |
| US9: Update my display name | Complete (optional) | PR #11; `test_profile.py`. |
| US10: Browse listings across pages | Complete (optional) | PR #14; `test_pagination.py` (36 tests). |
| US11: Save and manage bookmarked listings | Complete (optional) | PR #17; `test_bookmarks.py`. |

## Lessons learned

- Building stories in dependency order helped the team reuse account and
  database code.
- Start every branch from the latest `dev` and open pull requests into `dev`.
  The US5/US6 branch was started from `main` and conflicted with `dev` in
  7 files; the US4 branch had a similar problem with an older base.
- Code review caught real problems: a US4 branch that had replaced
  `src/app.py` with the starter version, merge conflicts in US5/US6, and an
  unstable ordering of same-timestamp listings that could repeat or skip a
  listing across pages.
- Run tests and Flake8 before opening a pull request and again after
  resolving conflicts.
- Try each feature by hand, not only through tests: seeded demo data and
  Docker Compose with PostgreSQL caught setup mistakes that the tests cannot.
- Keep generated Python caches out of commits while including the required
  complete HTML coverage report.
- Update story status and documentation when implementation changes, and
  record Scrum discussions when they happen. Three stories merged on the last
  day, so the documentation was updated late.

## Final validation (December 6, 2026)

- Full automated suite on `dev`: 140 tests passed.
- Flake8: passed.
- Application-only statement coverage: about 92% (about 97% when the test
  files are included). The report is in `htmlcov/index.html`.
- These checks use an isolated SQLite database. Docker Compose with
  PostgreSQL was exercised by hand for US8, US9, US10, and US11; a final
  `docker compose up --build` from `main` is the last deployment check after
  the release merge.

## Known follow-ups

- Saving a bookmark redirects to the first catalog page and loses the current
  page and filters.
- The database-failure branches of the bookmark routes are not tested.

US4 access policy: Carlos confirmed on December 6, 2026, that catalog
browsing requires login. Signed-out visitors are redirected to `/login`.

## Burndown

| Milestone | Planned points remaining | Actual points remaining |
| --- | ---: | ---: |
| Project start | 16 | 16 |
| End of Sprint 1 | 7 | 7 |
| End of Sprint 2 | 0 | 0 |

The burndown covers the 16 required points (US1-US6). The 11 optional points
(US7-US11) were completed in Sprint 3 and do not change it.

![Project burndown chart](../pics/burndown.png)
