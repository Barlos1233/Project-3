# 99/99/99-99:99

Participants: 

Notes...

## Daily scrum - December 6, 2026

Participants: Carlos Viramontes

- Validated `us10-pagination`: 127 tests passed, Docker Compose started,
  and merge checks against `main` and `dev` found no conflicts.
- Identified US8 (individual listing details) and US11 (bookmarks) as the
  optional stories still needing implementation.
- Created `us8-listing-details` from the latest `origin/dev` and implemented
  US8: stable detail pages, catalog links, login protection, and helpful
  missing-listing handling.
- Added four focused tests; all 131 tests pass locally and in a Compose test
  container. Flake8 and `git diff --check` pass.
- Exercised authenticated catalog-to-detail navigation against the Compose
  PostgreSQL database; the temporary smoke-test records were removed. The
  app remains up and its health endpoint returns 200.
- The new branch is based on `origin/dev`; no merge conflicts are present
  against that base.
- Next: review and merge `us8-listing-details`; US11 remains optional work.
- Blockers: none identified.

# 99/99/99-99:99

Participants: 

Notes...

# 99/99/99-99:99

Participants: 

Notes...

## Daily scrum - December 6, 2026

Participants: Carlos Viramontes

- Created `us11-bookmarks` from the latest `origin/dev`, keeping the US11
  changes on their own branch and separate from US8.
- Implemented unique per-user bookmarks, catalog save controls, a private
  bookmarks page, remove actions, and automatic cleanup when listings are
  deleted.
- Added nine focused tests. All 136 project tests pass locally and in a
  Compose test container; Flake8 and `git diff --check` pass.
- Exercised duplicate saves, bookmark persistence after re-login, current
  listing data, removal without deleting the listing, and listing-deletion
  cleanup against Compose PostgreSQL. Temporary test records were removed;
  Compose remains healthy.
- Next: review and merge `us11-bookmarks`.
- Blockers: none identified.

