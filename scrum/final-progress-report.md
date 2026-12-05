# Progress Report - Campus Lost & Found

Status: In progress as of December 4, 2026. Complete the remaining sections
after Sprint 3; this is not yet the final submission report.

## Sprint summaries

### Sprint 1

- Goal: Provide registration, login/logout, and lost-item listing creation.
- Completed implementation: US1, US2, and US3, totaling 9 points.
- Evidence: PRs [#2](https://github.com/Barlos1233/Project-3/pull/2),
  [#3](https://github.com/Barlos1233/Project-3/pull/3), and
  [#5](https://github.com/Barlos1233/Project-3/pull/5) were merged into dev.
- Automated check: 37 tests passed, with approximately 92% application-only
  coverage, using an isolated SQLite database. This does not verify a live
  Docker/PostgreSQL deployment.
- Remaining work: 7 points across US4, US5, and US6.
- Planning evidence: Mason and Carlos discussed story ownership and the
  branch workflow in Teams on November 30, 6:01-6:21 PM. The
  [planning notes](sprint_1/planning.md) link to the screenshot. No separate
  formal planning meeting is confirmed.

### Sprint 2

- Proposed goal: Finish the catalog and listing management, then verify the
  application and prepare the submission.
- Proposed scope: US4, US5, and US6, totaling 7 points.
- Optional stories US7–US11 are planned for Sprint 3, totaling 11 points.
  US7 and US9 have feature-branch implementations; US8, US10, and US11 remain
  to be implemented. This scope is separate from the original 7-point Sprint 2
  proposal.
- Planning coordination: Carlos and Saran discussed the next work in Teams
  on December 2, 11:40 AM-12:09 PM. Sprint dates, capacity, exact story
  assignments, and the final commitment still need to be recorded.
- Completed stories and actual points: To be recorded at the sprint review.
- Outcomes and blockers: To be recorded as work happens.

### Sprint 3 plan

- Planned optional scope: US7–US11, estimated at 11 points total.
- Goal: Implement, review, and accept the five optional stories.
- Dependencies: US9 depends on completed US2. US7, US8, and US10 depend on
  US4. US11 depends on US2, US4, and US5; confirm US4 acceptance and complete
  US5 before committing to US11.
- Dates, participants, capacity, and final commitment: Pending team planning.
- US7 and US9 have branch implementations; do not double-count their work.
  Record actual accepted points at the Sprint 3 review.

## User story status

| Story | Status | Evidence / notes |
| --- | --- | --- |
| US1: Register an account | Complete | PR #2; registration tests pass. |
| US2: Log in and log out | Complete | PR #3; login/logout tests pass. |
| US3: Create a lost item listing | Complete | PR #5; listing tests pass. |
| US4: Browse lost item listings | Saran Sukumar implemented the branch; catalog behavior verified; team acceptance review pending | Automated checks cover fields, Lost/Found status, newest-first order, and empty state; Docker HTTP smoke test passed. Confirm the login requirement. |
| US5: Edit and delete a listing | Not implemented in dev | Planned for Sprint 2. |
| US6: Mark an item as found | Not implemented in dev | Planned for Sprint 2. |
| US7: Search and filter listings | Implemented on feature branch; review pending | US7 tests and Docker checks documented in README. |
| US8: View an individual listing | Planned for Sprint 3; not implemented | Depends on US3 and US4. |
| US9: Update my display name | Implemented and tested on feature branch; review/merge pending | 76 tests pass; Docker/PostgreSQL HTTP smoke test passed December 4. |
| US10: Browse listings across pages | Planned for Sprint 3; not implemented | Depends on US4. |
| US11: Save and manage bookmarked listings | Planned for Sprint 3; blocked by prerequisite | Depends on US2, US4, and US5; US5 is not yet implemented in dev. |

## Lessons learned so far

- Building stories in dependency order helped the team reuse account and
  database code.
- Automated tests check registration, authentication, and listing creation.
- Run tests and Flake8 before opening a pull request.
- Keep generated Python caches out of commits while including the required
  complete HTML coverage report.
- Update story status and documentation when implementation changes.
- Record actual Scrum discussions when they happen instead of trying to
  reconstruct meetings later.
- US9 updates the existing User name field, so the feature does not require
  a database schema change.

## December 4 validation update

- Full automated suite: 76 tests passed.
- Flake8: passed.
- Application-only statement coverage: 93%.
- Docker Compose: app started and PostgreSQL reported healthy.
- US9 was exercised through HTTP requests against the Docker/PostgreSQL app,
  including invalid input, trimmed updates, and persistence across logout
  and login. Temporary test records were removed.
- US9 remains pending team acceptance and pull-request merge; these checks do
  not mark the story or Sprint 2 complete.
- US7–US11 are planned for Sprint 3. Their 11 estimated optional points remain
  separate from the required-story baseline.

## Burndown

| Milestone | Planned points remaining | Actual points remaining |
| --- | ---: | ---: |
| Project start | 16 | 16 |
| End of Sprint 1 | 7 | 7 |
| End of Sprint 2 | 0 | Pending |

The Sprint 2 value of 0 is the planned target. Do not record it as an actual
result until the remaining stories are completed and accepted.

![Project burndown chart](../pics/burndown.png)
