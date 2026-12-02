# Progress Report - Campus Lost & Found

Status: In progress as of December 2, 2026. Complete the remaining sections
after Sprint 2; this is not yet the final submission report.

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
- Planning coordination: Carlos and Saran discussed the next work in Teams
  on December 2, 11:40 AM-12:09 PM. Sprint dates, capacity, exact story
  assignments, and the final commitment still need to be recorded.
- Completed stories and actual points: To be recorded at the sprint review.
- Outcomes and blockers: To be recorded as work happens.

## User story status

| Story | Status | Evidence / notes |
| --- | --- | --- |
| US1: Register an account | Complete | PR #2; registration tests pass. |
| US2: Log in and log out | Complete | PR #3; login/logout tests pass. |
| US3: Create a lost item listing | Complete | PR #5; listing tests pass. |
| US4: Browse lost item listings | Implemented in part; acceptance review pending | Catalog code exists from US3. |
| US5: Edit and delete a listing | Not implemented in dev | Planned for Sprint 2. |
| US6: Mark an item as found | Not implemented in dev | Planned for Sprint 2. |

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

## Burndown

| Milestone | Planned points remaining | Actual points remaining |
| --- | ---: | ---: |
| Project start | 16 | 16 |
| End of Sprint 1 | 7 | 7 |
| End of Sprint 2 | 0 | Pending |

The Sprint 2 value of 0 is the planned target. Do not record it as an actual
result until the remaining stories are completed and accepted.

![Project burndown chart](../pics/burndown.png)
