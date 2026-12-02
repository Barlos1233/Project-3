Date/Time: 12/02/26

Participants: Mason Burril, Carlos Viramontes, Abdalbaset Taher, Trevor Strong, Saran Sukumar

Notes:
- What went well:
  - All three planned stories were completed in dependency order (US1, then US2, then US3).
  - Every story was merged into dev through a pull request that was reviewed by another team member.
  - Each story included automated tests, and the suite grew from 16 to 37 passing tests.
- What could be improved:
  - Compiled .pyc files, .coverage, and regenerated htmlcov files were committed and appeared in pull requests, which adds noise to reviews.
  - A flake8 line-length error reached a merged pull request because style checks were not run before the PR.
  - A pull request was closed and recreated (#4 to #5), and it was hard to find at first.
  - The burndown workbook still contains placeholder data and does not match the 16-point plan.
- Actions for Sprint 2:
  - Stop tracking __pycache__, .coverage, and htmlcov changes in pull requests.
  - Run pytest and flake8 before opening each pull request.
  - Update the burndown chart with actual remaining points after each sprint.
  - Check the existing catalog code against the US4 acceptance criteria before starting new work.
