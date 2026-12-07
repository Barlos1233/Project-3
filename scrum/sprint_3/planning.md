# Sprint 3 Planning - Optional stories

Status: All five optional stories, US7–US11, are implemented and merged
into `dev`.

Planning record: Story selection was coordinated through Teams and pull
requests. A separate planning meeting date and participant list have not
been verified.

Sprint start/end dates: December 3, 2026 (planning) to December 6, 2026 (sprint review).

Team size: 5 members. No point-based capacity estimate was made; 11 points were committed and 11 were completed.

Sprint goal: Implement, review, and validate the five optional stories
after the required functionality was available.

| Order | Story | Points | Dependencies |
| ---: | --- | ---: | --- |
| 1 | US7: Search and filter listings | 2 | US4 |
| 2 | US8: View an individual listing | 2 | US3, US4 |
| 3 | US9: Update my display name | 2 | US2 |
| 4 | US10: Browse listings across pages | 2 | US4 |
| 5 | US11: Save and manage bookmarked listings | 3 | US2, US4, US5 |
| | **Planned total** | **11** | |

Implementation owners:
- Mason Burrill: US7 and US9.
- Carlos Viramontes: US8 and US11.
- Abdalbaset Taher: US10.

The implementation dependencies are merged into `dev`. US7, US8, and
US10 build on the catalog. US11 also uses listing ownership and deletion
behavior.

The 11 optional points are tracked separately from the 16 required points.

## Final outcome

- US7 merged in PR #10.
- US9 merged in PR #11.
- US10 merged in PR #14.
- US8 merged in PR #16.
- US11 merged in PR #17.

The [Sprint 3 review](review.md) records the outcomes. Work completed on
earlier feature branches was not counted twice.

Current access policy: Catalog browsing requires login. Signed-out
visitors are redirected to `/login`.


## Board evidence

![Sprint 3 task board captured December 6, 2026](board.png)

This snapshot shows US1-US7 and US9-US10 completed, with US8 and US11 still
in progress at capture time. The [Sprint 3 review](review.md) records the
final completion and merge outcome.
