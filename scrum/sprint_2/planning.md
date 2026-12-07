# Sprint 2 Planning - Listing management

Status: US4, US5, and US6 are implemented and merged. The original planning
record was incomplete; the completion update below records the final outcome.

Recorded coordination exchange: December 2, 2026, 11:40 AM-12:09 PM, as
displayed in Teams.

Participants visible in that exchange: Carlos Viramontes and Saran Sukumar.

Evidence: [Team chat screenshot](../evidence/team-chat-2026-12-02-2.png).

Sprint start/end dates: December 2, 2026 (planning chat) to December 6, 2026 (sprint review).

Sprint goal: Finish the catalog and listing management, then check the
application, documentation, tests, and Docker setup.

| Order | Story | Points | Dependencies |
| ---: | --- | ---: | --- |
| 1 | US4: Browse lost item listings | 2 | US3 |
| 2 | US5: Edit and delete a listing | 3 | US2, US3 |
| 3 | US6: Mark an item as found | 2 | US2, US3 |
| | **Original Proposed total** | **7** | |

US1, US2, and US3 are implemented in dev. US4 already has catalog code from
US3; check it against every acceptance criterion before marking it complete.

Estimated capacity: 5 team members. No point-based capacity estimate was made; 7 points were committed and 7 were completed.

Story owners, confirmed from the completed work: Saran Sukumar handled
US4; Trevor Strong handled US5 and US6.

Points remaining at the start of this plan: 7.

Target points remaining after the sprint: 0. This is a target, not an actual
result.

Planning discussion checklist:

- Agree on dates, available time, story owners, and the sprint commitment.
- Confirm whether browsing the catalog should require login.
- Include time for tests, documentation, and deployment checks.
- Record further planning dates, participants, decisions, and blockers here.

The team agreed to continue work on separate branches and submit pull
requests. A suggestion to add dev review protection was discussed, but this
document does not claim that protection has been enabled.

This chat records coordination for the next work. It does not establish a
formal meeting, a final capacity estimate, or a complete sprint commitment.

Actual completion belongs in the sprint review. Leave future results pending
until the work and the review have happened.

## Completion update - December 6, 2026

US4 merged in PR #6 on December 4. US5 and US6 merged in PR #13 on
December 5. All 7 required points assigned to this sprint are implemented,
leaving 0 required points remaining.

Catalog browsing requires login. Signed-out visitors are redirected
to `/login`.

The dated entries below record earlier planning and implementation states.
Missing planning dates and capacity estimates have not been reconstructed.


## December 3 update: US7

Mason selected US7, search and filter listings, as optional work worth
2 story points. Implementation uses the catalog already available in dev.
US4 acceptance review and US7 review remain pending.

This adds 2 points of scope beyond the original 7-point Sprint 2 proposal.
The required project scope remains 16 points. Keep the original Sprint 1
burndown values and record the additional scope separately.

## December 4 update: US9

The `us9-display-name` feature branch contains the US9 display-name update
flow and its tests. The branch author is Mason. The story is estimated at
2 points and remains subject to team acceptance and pull-request review;
do not count it as merged or complete yet.

US9 adds 2 optional points beyond the original Sprint 2 proposal. Together
with US7, the optional feature-branch work represents 4 added points. Keep
the original 7-point required Sprint 2 estimate and the 16-point required
project baseline unchanged.

Validation on December 4: 76 automated tests passed, Flake8 passed, and the
US9 HTTP smoke test passed against the Docker/PostgreSQL services. These
results verify the branch behavior but do not establish Sprint completion.

## December 4 scope update: optional stories moved to Sprint 3

The current plan is to schedule all optional stories, US7–US11, in Sprint 3
for an estimated total of 11 points. The earlier US7 and US9 notes record
feature-branch work; they are not Sprint 2 commitments. Keep the original
7-point Sprint 2 required scope and 16-point project baseline unchanged.
See [Sprint 3 planning](../sprint_3/planning.md) for the full scope and
dependency gates.

## Board evidence

![Sprint 2 task board captured December 2, 2026](board.png)

This is an in-progress snapshot: US1-US4 are marked completed, while US5
and US6 are marked in progress. See the [Sprint 2 review](review.md) for the
final sprint outcome.