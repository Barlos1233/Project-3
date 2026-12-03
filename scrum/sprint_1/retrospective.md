Date/Time: 12/02/26

Participants: Mason Burril, Carlos Viramontes, Abdalbaset Taher, Trevor Strong, Saran Sukumar

Notes:
- What went well:
  - All three planned stories were completed in dependency order (US1, then US2, then US3).
  - Each story was merged into dev through a pull request. PR #2 and PR #5 have recorded GitHub approvals. PR #3 has no recorded GitHub review; confirm whether a review happened elsewhere.
  - Each story included automated tests, and the suite grew from 16 to 37 passing tests.
- What could be improved:
  - Compiled .pyc files, .coverage, and regenerated htmlcov files were committed and appeared in pull requests, which adds noise to reviews.
  - A flake8 line-length error reached a merged pull request because style checks were not run before the PR.
  - A pull request was closed and recreated (#4 to #5), and it was hard to find at first.
  - The burndown workbook still contains placeholder data and does not match the 16-point plan.
- Actions for Sprint 2:
  - Stop tracking generated Python caches and the raw .coverage file. Keep the required HTML coverage report and include all of its pages and assets when updating it.
  - Run pytest and flake8 before opening each pull request.
  - Update the burndown chart with actual remaining points after each sprint.
  - Check the existing catalog code against the US4 acceptance criteria before starting new work.
