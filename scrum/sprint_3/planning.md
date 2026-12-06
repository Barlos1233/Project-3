# Sprint 3 Planning - Optional stories

Status: Sprint 3 scope is US7–US11. Meeting evidence and story-point
capacity have not been recorded.

Method: Not recorded.

Recorded planning date: December 3, 2026. Exact time was not recorded.

Participants: All teammates.

Sprint goal: Plan, implement, review, and validate all five optional stories,
US7 through US11, subject to team capacity and dependency completion.

| Order | Story | Points | Dependencies |
| ---: | --- | ---: | --- |
| 1 | US7: Search and filter listings | 2 | US4 |
| 2 | US8: View an individual listing | 2 | US3, US4 |
| 3 | US9: Update my display name | 2 | US2 |
| 4 | US10: Browse listings across pages | 2 | US4 |
| 5 | US11: Save and manage bookmarked listings | 3 | US2, US4, US5 |
| | **Planned total** | **11** | |

Additional work: Review and integrate the existing US7 and US9 branch
implementations; implement US8, US10, and US11.

Team size: 5 members. The team's story-point capacity and availability were
not recorded; confirm that 11 points fit before finalizing the commitment.

Dependencies: US9 depends on US2, which is complete. US7, US8, and US10 depend
on US4; confirm its acceptance before completing those stories. US11 also
depends on US5, which was not yet implemented in dev as of December 4, 2026.
Complete these prerequisites before dependent work or revise the sprint
commitment.

Planned optional points remaining: 11 at the start and 0 after Sprint 3 if
all five stories are accepted. This is a target, not an actual result.
Keep optional work separate from the required 16-point baseline.

## Planning decisions and follow-up

- US7 (PR #10), US9 (PR #11), and US10 (PR #14) are merged into `dev`.
- US8 is implemented on `us8-listing-details`; review and merge are pending.
- US11 remains unimplemented. Its US5 prerequisite is merged; confirm US4
  acceptance before finalizing the remaining dependency gate.
- Confirm story owners and capacity with the team.
- Record acceptance in the Sprint 3 review. Do not double-count work already
  completed on feature branches.

## Board evidence

The current [board image](board.png) is a placeholder, not a screenshot of
the Sprint 3 task board. Replace it with actual board evidence when available.
