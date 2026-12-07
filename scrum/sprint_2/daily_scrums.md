# 12/02/26

Participants: Carlos Viramontes, Saran Sukumar, Mason Burrill

Notes:
- Saran was asked to check the Sprint 2 plan in dev and start the next user story on a separate branch, with a pull request before merging. Saran agreed to work on it that day.
- Saran finished US4 (browse listings) and opened a pull request into dev for review.
- A pull request for documentation, test, and coverage cleanup was also opened (#7) and later merged.
- The team agreed to require a review before merging into dev.
- Blockers: none reported.

# 12/03/26

Participants: Mason Burrill, Trevor Strong

Notes:
- The five optional user stories were documented in a pull request (#9), which was merged into dev.
- Mason implemented US7 (search and filter listings); the pull request (#10) was merged into dev.
- Trevor confirmed he will take US5 and US6 on a separate implementation branch and finish them before Friday.
- Optional stories were claimed in chat: US7 (Mason), US8, and US9.
- Blockers: none reported.

# 12/04/26

Participants: Saran Sukumar, Mason Burrill, Trevor Strong

Notes:
- Saran received a change request on the US4 pull request: restore src/app.py from the latest dev, sync with dev (which now includes US7), check the existing tests against the US4 acceptance criteria, keep the US7 search and filters, run the full tests and flake8, regenerate coverage, and push to the existing branch. Saran restored app.py and pushed the update; US4 was merged into dev (#6).
- Mason implemented US9 (display name); the pull request (#11) was merged into dev.
- Trevor opened a pull request for US5 and US6 and was asked to redo it with dev as the base branch. US5 and US6 are not on dev yet.
- US8 and US10 are not on dev yet. The remaining optional stories depend on US4, which is now merged.
- Blockers: the US5/US6 pull request needs its base changed to dev before it can be reviewed.

## US4 work update - December 4, 2026

This is a work attribution, not a record of a confirmed stand-up meeting.

Contributor: Saran Sukumar

Story: US4 - Browse lost item listings

Branch: `saran-us4`

- Saran implemented the catalog work for US4 on this branch.
- Branch validation checked the catalog fields, Lost/Found display,
  newest-first order, and empty-catalog message.
- Follow-up: the catalog currently redirects signed-out visitors to login.
  Confirm this access rule during the team's US4 acceptance review.

# 12/05/26

Participants: Abdalbaset Taher, Carlos Viramontes

Notes:
- Abdalbaset reviewed the US5/US6 pull request (#13) from Trevor's US5-and-US6 branch. The code and tests were correct, but the branch had been built from main and conflicted with dev in 7 files.
- Abdalbaset merged dev into the US5-and-US6 branch, resolved the conflicts, and pushed three small fixes on the branch: a newest-first tie-break for My listings, tests for the database-failure paths, and README status updates. 91 tests pass and flake8 is clean.
- Carlos approved the pull request and it was merged into dev (#13). US5 and US6 are now on dev, which completes all required stories (US1-US6).
- Blockers: none.
