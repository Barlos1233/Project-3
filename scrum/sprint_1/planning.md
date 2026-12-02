# Sprint 1 Planning - Application foundation

Status: Planning decisions recorded from the team's asynchronous discussion.

Method: Teams team chat. A separate formal meeting is not confirmed.

Recorded planning exchange: November 30, 2026, 6:01-6:21 PM, as displayed
in Teams.

Participants visible in that exchange: Mason Burril and Carlos Viramontes.

Evidence: [Team chat screenshot](../evidence/team-chat-2026-12-02-1.png).

Sprint goal: Let users register, log in, and report lost items.

| Order | Story | Points | Dependencies |
| ---: | --- | ---: | --- |
| 1 | US1: Register an account | 3 | None |
| 2 | US2: Log in and log out | 3 | US1 |
| 3 | US3: Create a lost item listing | 3 | US2 |
| | **Planned total** | **9** | |

Additional work: Set up the Flask application, PostgreSQL, Docker Compose,
templates, and the main/dev branch workflow.

Team size: 5 members. The estimated sprint capacity and availability were
not recorded; team size is not a story-point capacity estimate.

Dependencies: Complete US1 before US2, and US2 before US3.

Planned remaining points: 16 at project start and 7 after Sprint 1.

## Decisions from the discussion

- The project scope contains six required stories totaling 16 points.
- The existing Teams sprint board was proposed for tracking work.
- Carlos confirmed at 6:02 PM that the stories were available. Mason claimed
  US1 at 6:06 PM.
- Mason requested a dev branch and main protection at 6:12 PM. Carlos
  replied at 6:21 PM and noted that dev already existed. The messages do
  not establish exactly when protection was enabled.

Later progress messages are separate from the planning exchange: Mason
announced his US1 pull request at 8:27 PM on November 30. Carlos reported
on December 1 that he was working on US3 and Abdalbaset had finished US2.

The implementation outcome is recorded separately in the
[Sprint 1 review](review.md). These notes document the recorded chat; they
do not claim that a separate formal planning meeting took place.

## Board evidence

The existing [board image](board.png) shows an early state, with US1 in
progress and US2/US3 not started. Its capture date is not recorded. It is
not the completed Sprint 1 board; the review and merged PRs record the
later outcome.
