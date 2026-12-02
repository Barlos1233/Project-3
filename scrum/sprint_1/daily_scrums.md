# 11/30/26-6:13

Participants: Mason Burril

Notes:
- Project setup work is underway, including the application structure, dependencies, Docker/PostgreSQL setup, and project documentation.
- Mason Burril is working on US1: Register an account.
- US1 is in progress; no completion was reported.
- Blockers: none provided.

# 11/30/26-6:14

Participants: Carlos Viramontes

Notes:
- Carlos Viramontes set up the initial project structure and development environment.
- Setup includes the Flask scaffold, dependency list, Docker Compose/PostgreSQL configuration, and project documentation structure.
- Blockers: none provided.

# 12/01/26-5:10

Participants: Abdalbaset Taher

Notes:
- Completed since last scrum: US1 (registration) was finished and merged into dev (PR #2).
- Done: implemented US2 (login and logout) on branch us2-login-logout, including a login_required decorator for protecting listing routes. Added 13 tests; all 29 project tests passed. Opened PR #3 into dev for review.
- Next: get the US2 PR reviewed and merged. After the merge, US3 (create a lost item listing) is unblocked.
- Blockers: none. Local dependency setup caused a short delay, and it is resolved.
- Team note: compiled __pycache__ (.pyc) files are tracked in the repository and show up as modified in pull requests. We should remove them from tracking.

# 12/02/26

Participants: Carlos Viramontes

Notes:
- Implemented and documented US3 listing creation on `feature/user-story-3`.
- All 8 US3 tests passed; Docker Compose verification confirmed registration,
  login, and listing creation work.
- Blockers: none.

# 12/02/26-11:25

Participants: Abdalbaset Taher

Notes:
- Done: US2 (PR #3) was merged into dev. Reviewed and merged US3 (PR #5). All 37 tests pass on the US3 branch.
- Review findings: flake8 reports one line over 79 characters (src/routes.py line 110), and routes.py has a duplicate import from src.auth. Both are small fixes.
- Observation: the US3 PR also implements most of US4 (catalog newest first, all listing fields, status, empty-state message). US4 needs verification against its acceptance criteria rather than a rebuild.
- Next: update Sprint 1 review and retrospective notes, then correct the burndown chart.
- Blockers: PR #4 was closed and recreated as #5, which caused some confusion about where the PR was. No other blockers.
