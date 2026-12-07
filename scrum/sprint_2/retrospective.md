Date/Time: 12/06/26

Participants: Saran Sukumar, Mason Burrill, Trevor Strong, Carlos Viramontes, Abdalbaset Taher

Notes:
- What went well:
  - Pull requests went through review and review caught real problems: the change request on US4 found that src/app.py had been replaced with the starter version, which would have removed the login and catalog setup, and the review of US5/US6 found the merge conflicts before anything reached dev.
  - All three Sprint 2 stories (US4, US5, US6) were completed and merged into dev, so every required story (US1-US6) is now on dev.
  - The test suite kept growing with each story, from 37 tests at the end of Sprint 1 to 91 when US5 and US6 merged, with flake8 clean. Generated Python cache files and the raw coverage file are no longer tracked.
  - Story ownership was coordinated in chat, and the optional stories were documented in a pull request before anyone started them.
- What could be improved:
  - The US5/US6 branch was started from main instead of the latest dev, so its pull request had to be redone with dev as the base and still conflicted with dev in 7 files. The US4 branch had a similar problem with an older base.
  - Sprint dates and team capacity for Sprint 2 were never recorded in the planning notes.
  - US5 and US6 were the last required stories to merge (12/05), so review and fixes happened late in the sprint.
  - The US5/US6 pull request was opened with no description, which made it harder to review.
- Actions for the rest of the project:
  - Branch from the latest dev before starting a story, and sync the branch with dev before opening the pull request.
  - Open every pull request with dev as the base branch and write a short description.
  - Record sprint dates and capacity in the planning notes.
  - Before merging dev into main, update the README test numbers, coverage report, burndown chart, and final progress report.
