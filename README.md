# Campus Lost & Found

## Mission

Campus Lost & Found helps students, faculty, and staff report and recover
lost belongings on campus. Users can create lost-item listings, browse the
catalog, and eventually update their own listings when items are found.

Repository: [Project-3](https://github.com/Barlos1233/Project-3).
The original course requirements are in [ASSIGNMENT.md](ASSIGNMENT.md).

## Current progress

| Story | Status |
| --- | --- |
| US1: Register an account | Implemented and merged in PR #2 |
| US2: Log in and log out | Implemented and merged in PR #3 |
| US3: Create a lost item listing | Implemented and merged in PR #5 |
| US4: Browse lost item listings | Implemented and merged in PR #6; acceptance review is pending on login policy |
| US5: Edit and delete a listing | Implemented and merged in PR #13 |
| US6: Mark an item as found | Implemented and merged in PR #13 |
| US7: Search and filter listings (Optional) | Implemented and merged in PR #10 |
| US8: View an individual listing (Optional) | Implemented and merged in PR #16 |
| US9: Update my display name (Optional) | Implemented and merged in PR #11 |
| US10: Browse listings across pages (Optional) | Implemented and merged in PR #14 |
| US11: Save and manage bookmarked listings (Optional) | Implemented and merged in PR #17 |

All eleven stories (US1-US6 required, US7-US11 optional) are merged into
`dev`. The catalog requires users to log in; confirm that access rule during
the US4 acceptance review. US9 updates the existing `User.name` field and
does not change account email or password. US11 adds a `bookmarks` table.

## Use case diagram

```mermaid
flowchart LR
    CampusUser([Campus user])
    subgraph CampusLostFound[Campus Lost & Found]
        Register((Register account))
        Auth((Log in / log out))
        Browse((Browse listings))
        Create((Create listing))
        Manage((Edit / delete own listing))
        Found((Mark own item found))
        Search((Search and filter listings))
        Detail((View an individual listing))
        Bookmark((Save and manage bookmarks))
        Profile((Update my display name))
    end
    CampusUser --- Register
    CampusUser --- Auth
    CampusUser --- Browse
    CampusUser --- Create
    CampusUser --- Manage
    CampusUser --- Found
    CampusUser --- Search
    CampusUser --- Detail
    CampusUser --- Bookmark
    CampusUser --- Profile
```

The diagram retains all required stories (US1–US6) and shows optional
features US7–US11, including US8 and US11 implementations pending merge.

PlantUML source: [uml/use-case.wsd](uml/use-case.wsd).

## Required user stories

### US1: Register an account

As a campus member, I want to register an account so that I can create and
manage lost item listings.

Acceptance criteria:

1. A user can register using a name, email, and password.
2. The email must be unique.
3. All required fields must be completed.
4. Passwords must be stored securely using hashing.
5. Successful registration redirects the user to the login page.
6. Invalid registration displays an appropriate error message.

### US2: Log in and log out

As a registered user, I want to log in and log out so that I can securely
manage my listings.

Acceptance criteria:

1. Users can log in using a valid email and password.
2. Incorrect credentials display an error.
3. Successful login redirects the user to the homepage.
4. Users can log out of their accounts.
5. Unauthenticated users cannot create or modify listings.

### US3: Create a lost item listing

As a registered user, I want to create a lost item listing so that other
campus members can help locate my belongings.

Acceptance criteria:

1. Logged-in users can access a listing creation form.
2. Users can enter an item name, description, category, location, and date lost.
3. Required fields cannot be empty.
4. The listing is stored in the database.
5. New listings automatically receive a status of "Lost."
6. The listing appears in the campus catalog.

### US4: Browse lost item listings

As a campus member, I want to browse lost item listings so that I can identify
missing belongings.

Acceptance criteria:

1. Users can view all published listings.
2. Each listing displays the item name, description, location, category, and date lost.
3. Each listing displays whether the item is lost or found.
4. Listings are displayed from newest to oldest.
5. An appropriate message is displayed when no listings exist.

### US5: Edit and delete a listing

As a registered user, I want to edit or delete my lost item listings so that I
can correct information or remove unnecessary listings.

Acceptance criteria:

1. Users can view their own listings.
2. Users can edit information in their own listings.
3. Changes are saved in the database.
4. Users can delete their own listings.
5. Users cannot edit or delete listings belonging to another user.

### US6: Mark an item as found

As a registered user, I want to mark my lost item as found so that other
campus members know it is no longer missing.

Acceptance criteria:

1. Users can mark their own lost items as found.
2. The item status changes from "Lost" to "Found."
3. The updated status is saved in the database.
4. The catalog displays the updated status.
5. Users cannot change the status of another user's listings.

## Required product backlog

US1–US6 are required. Business value uses a 1–10 scale.
Optional candidates are listed separately below.

To make the priority scores reproducible, use:
**Priority = business value - dependency penalty.**

- Penalty 0: the story has no prerequisites.
- Penalty 1: it has prerequisites, and all of them have no prerequisites.
- Penalty 2: at least one prerequisite also depends on an earlier story.

The penalty is capped at 2. This rule preserves the scores in the original
team-chat proposal. Prerequisites must be completed before dependent work,
even if two stories have the same priority score.

| ID | User story | Business value | Story points | Dependencies | Priority |
| --- | --- | ---: | ---: | --- | ---: |
| US1 | Register account | 10 | 3 | None | 10 |
| US2 | Login/logout | 10 | 3 | US1 | 9 |
| US3 | Create listing | 10 | 3 | US2 | 8 |
| US4 | Browse listings | 9 | 2 | US3 | 7 |
| US5 | Edit/delete listing | 8 | 3 | US2, US3 | 6 |
| US6 | Mark item as found | 9 | 2 | US2, US3 | 7 |
| **Required total** | | | **16** | | |

## Optional stretch backlog

merged into `dev`; US8 and US11 are implemented on separate feature branches
pending review and merge.
US1–US6 remain the required project scope.

Before selecting an optional story, agree on an owner, confirm the estimate,
and add the work to the sprint plan. Required work takes priority.

The business values and estimates below are proposed planning values.
Priority uses the same dependency-penalty rule as the required backlog.

| ID | Optional story | Business value | Story points | Dependencies | Priority | Owner | Status |
| --- | --- | ---: | ---: | --- | ---: | --- | --- |
| US7 | Search and filter listings | 8 | 2 | US4 | 6 | Mason | Implemented and merged in PR #10 |
| US8 | View an individual listing | 6 | 2 | US3, US4 | 4 | Carlos Viramontes | Implemented on `us8-listing-details`; review and merge pending |
| US9 | Update my display name | 5 | 2 | US2 | 3 | Mason | Implemented and merged in PR #11 |
| US10 | Browse listings across pages | 5 | 2 | US4 | 3 | bbaaset | Implemented and merged in PR #14 |
| US11 | Save and manage bookmarked listings | 6 | 3 | US2, US4, US5 | 4 | Carlos Viramontes | Implemented on `us11-bookmarks`; review and merge pending |

The optional stories total 11 estimated points and are planned for Sprint 3.
US7, US9, and US10 are merged into `dev`; US8 and US11 are implemented on
feature branches pending review. US11 depends on US2, US4, and US5; US5 is
merged, and the US4 acceptance review remains. Keep this optional
scope separate from the 16-point required
baseline and the original Sprint 2 proposal.

When an optional story is selected, record the added scope on that date.
Keep the original project baseline and previously recorded sprint results.

Status meanings:

- Not selected: available idea with no current commitment.
- Selected: assigned to an owner and included in the sprint plan.
- Planned for Sprint 3: included in the Sprint 3 scope; capacity and
  dependency gates still need confirmation.
- In progress: implementation or testing is underway.
- Implemented on feature branch: code and tests exist, but review and merge
  into `dev` are still pending.
- Complete: acceptance criteria pass, tests pass, and the reviewed pull
  request has been merged into dev.

### US7: Search and filter listings (Optional)

As a campus member, I want to search and filter the catalog so that I can
find listings related to my missing belongings.

Acceptance criteria:

1. Signed-in users can search listing titles and descriptions using
   case-insensitive text matching.
2. Users can filter listings by category and by Lost or Found status.
3. Search and filters can be combined, and results match all selected
   conditions.
4. Matching listings remain ordered from newest to oldest.
5. A clear message appears when no listings match.
6. Clearing the search and filters restores the full catalog.

### US8: View an individual listing (Optional)

As a campus member, I want each listing to have its own page so that I can
open, revisit, or share a specific item report.

Acceptance criteria:

1. Clicking a listing in the catalog opens the correct listing's detail
   page.
2. The page displays the title, description, category, location, date lost,
   and current status.
3. Each listing has a stable URL that opens the same listing when revisited
   or shared.
4. Detail pages follow the application's existing login requirement.
5. A missing or deleted listing displays a helpful 404 page.
6. Users can return to the catalog from the detail page.

### US9: Update my display name (Optional)

As a registered user, I want to update my display name so that my account
shows the name I currently use.

Acceptance criteria:

1. Signed-in users can access a form for changing their own display name.
2. Leading and trailing whitespace is removed, and the name must contain
   between 1 and 100 characters after trimming.
3. Invalid names display an error without changing the saved name.
4. A valid change is saved and remains after logging out and back in.
5. The updated name appears in the navigation and other places that display
   the account name.
6. Users cannot change another user's name through this feature.
7. Changing the display name does not change the account's email or password.

### US10: Browse listings across pages (Optional)

As a campus member, I want the catalog divided into pages so that I can
browse a large number of reports without one long page.

Acceptance criteria:

1. Each catalog page displays at most 10 listings.
2. Next and Previous controls allow users to move between available pages.
3. Listings remain in a consistent newest-first order.
4. For an unchanged set of listings, each matching listing appears exactly
   once across the pages.
5. An empty catalog displays a clear message.
6. Invalid or nonexistent page numbers display a helpful message instead
   of causing a server error.
7. If US7 is implemented, changing pages preserves the current search and
   filter selections.

### US11: Save and manage bookmarked listings (Optional)

As a registered user, I want to bookmark listings so that I can return to
reports that might match my missing belongings.

Acceptance criteria:

1. Signed-in users can save a listing to their own bookmarked list.
2. Saving the same listing more than once does not create duplicate
   bookmarks.
3. Users can view their bookmarked listings after logging out and back in.
4. Users can remove a bookmark without deleting the original listing.
5. Users can only view and manage their own bookmarked list.
6. Saved entries display the listing's current information and status.
7. Deleting a listing does not leave broken entries or prevent the owner
   from deleting it.

## Sprint plan and progress

| Sprint | Scope | Planned points | Current evidence |
| --- | --- | ---: | --- |
| Sprint 1 | US1, US2, US3 | 9 | All three stories merged into dev |
| Sprint 2 | US4, US5, US6 | 7 | All three merged (PR #6, PR #13); 7 of 7 points |
| Sprint 3 | Optional US7–US11 | 11 estimated | All five merged (PRs #10, #11, #14, #16, #17); 11 of 11 points |

The team coordinated through Teams messages. See the planning notes for
recorded dates and participants. Do not treat chat coordination as evidence
that an unrecorded formal meeting occurred. Capacity and remaining planning
details should be agreed and recorded by the team.

Actual remaining points are **16 at the start**, **7 after Sprint 1**, and
**0 after Sprint 2**. The optional stories US7-US11 (11 points) were completed
in Sprint 3; they do not change the required-story baseline or the burndown.
See [scrum/sprint_3/planning.md](scrum/sprint_3/planning.md) for the plan and
[scrum/sprint_3/review.md](scrum/sprint_3/review.md) for the outcome.

![Project burndown chart](pics/burndown.png)

Source workbook: [burndown.xlsx](burndown.xlsx).
Progress report: [scrum/final-progress-report.md](scrum/final-progress-report.md).

## Diagrams

### Listing creation sequence

The implemented US3 flow validates the form, creates a listing for the
signed-in user, saves it, and redirects to the catalog.

```mermaid
sequenceDiagram
    actor User
    participant UI as Presentation (route/form)
    participant Service as Business logic
    participant Repository as Data access
    participant DB as PostgreSQL
    User->>UI: Submit listing details
    UI->>UI: Validate fields and CSRF token
    UI->>Service: Create listing for signed-in user
    Service->>Repository: Save listing with Lost status
    Repository->>DB: Insert listing
    DB-->>Repository: Created listing
    Repository-->>Service: Listing
    Service-->>UI: Creation result
    UI-->>User: Redirect to catalog with new listing
```

PlantUML source: [uml/sequence-US3.wsd](uml/sequence-US3.wsd).

### Domain class diagram

```mermaid
classDiagram
    class User {
        +int id
        +string name
        +string email
        +string password_hash
        +datetime created_at
    }
    class Listing {
        +int id
        +int user_id
        +string title
        +text description
        +string category
        +string location
        +date date_lost
        +string status
        +datetime created_at
        +datetime updated_at
    }
    User "1" --> "0..*" Listing : owns
```

PlantUML source: [uml/class.wsd](uml/class.wsd).

## Application structure

- `app.py` creates the Flask app and serves the catalog and health check.
- `auth.py` loads the current user and protects authenticated routes.
- `forms.py`, `routes.py`, and templates handle user input and pages.
- `services.py` handles account and listing business rules.
- `repositories.py` reads and writes database records.
- `models.py` defines User, Listing, and Bookmark; `extensions.py` shares database and
  CSRF extensions.

The app uses presentation, business logic, and data access layers.
Docker Compose runs Flask and PostgreSQL in separate containers. Automated
tests use isolated in-memory SQLite databases, not the development database.

### Implemented routes

| Method | Route | Purpose |
| --- | --- | --- |
| GET | `/` | Show the signed-in catalog (10 listings per page) with optional text, category, status filters, and `page` |
| GET, POST | `/register` | Register an account |
| GET, POST | `/login` | Authenticate a user |
| POST | `/logout` | Log out |
| GET, POST | `/listings/create` | Create a listing while signed in |
| GET, POST | `/profile` | Update the signed-in user's display name |
| GET | `/listings/mine` | Show the signed-in user's listings |
| GET, POST | `/listings/<id>/edit` | Edit an owned listing |
| POST | `/listings/<id>/delete` | Delete an owned listing |
| POST | `/listings/<id>/found` | Mark an owned listing as found |
| GET | `/listings/<id>` | Show one listing's details |
| GET | `/bookmarks` | Show the signed-in user's saved listings |
| POST | `/listings/<id>/bookmark` | Save a listing |
| POST | `/bookmarks/<id>/remove` | Remove a saved listing |
| GET | `/health` | Check the database connection |

## Run locally with Docker

1. Open Docker Desktop and wait for its engine to start.
2. In a terminal opened at the project root, run:

   ```powershell
   docker compose up --build -d
   docker compose ps
   ```

3. Open [http://localhost:5000](http://localhost:5000).
4. Register an account, log in, and use **Create listing**.

View startup errors with `docker compose logs web`.
Stop the services with `docker compose down`. PostgreSQL data remains in the
named volume. Do not remove the volume unless you intend to erase local data.

The included credentials, signing-key fallback, and debug setting are for
local development. Before public deployment, set a private `SECRET_KEY` and
disable `FLASK_DEBUG` in the web container.

## Testing

Create a local environment and install the pinned requirements:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m flake8 --jobs=1 src tests
```

Latest automated validation (December 6, 2026, `dev` after all eleven stories
merged): **140 tests passed**, Flake8 passed, and application-only statement
coverage was approximately **92%**. These checks used an isolated SQLite
database. They do not establish that a live Docker/PostgreSQL deployment has
passed its manual checks; those were run separately (see below).

| Test file | Tests | Covers |
| --- | ---: | --- |
| `test_registration.py` | 15 | US1 |
| `test_login.py` | 13 | US2 |
| `test_whitebox.py`, `test_blackbox.py` | 1 + 8 | US3 |
| `test_app.py` | 1 | App factory and health check |
| `test_listing_management.py` | 14 | US5, US6 |
| `test_catalog_filters.py` | 21 | US4, US7 |
| `test_listing_detail.py` | 4 | US8 |
| `test_profile.py` | 18 | US9 |
| `test_pagination.py` | 36 | US10 |
| `test_bookmarks.py` | 9 | US11 |
| **Total** | **140** | |

### White-box test

File: [tests/test_whitebox.py](tests/test_whitebox.py).

`test_create_listing_service_sets_owner_and_lost_status` calls the listing
service directly. It checks the saved record, authenticated owner, trimmed
text fields, and initial Lost status. Result: passed in automated validation.
The functionality under test is US3 listing creation, not authentication.

### Black-box tests

File: [tests/test_blackbox.py](tests/test_blackbox.py).

These tests submit HTTP requests and inspect redirects and rendered pages.
They do not inspect the ORM or database internals. Creating an account and
logging in are setup steps; the functionality under test is US3.

| Case | Expected result | Automated outcome |
| --- | --- | --- |
| Signed-in user submits valid details | Redirect to catalog; item details and Lost status appear | Passed |
| Each required listing field is blank | Field error appears; catalog remains empty | Passed for all five fields |
| Anonymous visitor requests the form | Redirect to login | Passed |

US4 checks now cover all displayed fields, both Lost and Found status,
newest-first ordering, and the empty-catalog message. The Docker Compose
HTTP smoke check also verified catalog content and the signed-out redirect.
The remaining acceptance decision is whether catalog browsing should require
login; signed-out visitors currently redirect to `/login`.

### Search and filter tests

File: [tests/test_catalog_filters.py](tests/test_catalog_filters.py).

These tests check title and description searches, category and status
filters, combined filters, newest-first ordering, empty results, and
clearing filters. They also check login protection, invalid input, and
database-error handling.

Validation when US7 merged (December 3, 2026): 58 tests passed, Flake8 passed,
and application-only statement coverage was approximately 93%.
These tests used an isolated SQLite database.

US7 Docker/browser test results passed.

### Display name update tests

File: [tests/test_profile.py](tests/test_profile.py).

The tests cover login protection, trimming and length boundaries, invalid
input without changing the saved name, persistence after logging out and
back in, CSRF validation, attempts to change another user's account or
credentials, and database failure handling.

Validation when US9 merged (December 4, 2026): **76 tests passed**, Flake8 passed,
and application-only statement coverage was **93%**.

Docker/PostgreSQL verification on December 4 exercised registration, login,
invalid and valid name changes, and persistence after logout/login through
HTTP requests. The existing email/password still authenticated, the
containers were healthy, and temporary test data was removed. This was an
HTTP smoke test, not a browser test.

### Listing management tests

File: [tests/test_listing_management.py](tests/test_listing_management.py).

These tests cover US5 and US6: owners can edit, delete, and mark their own
listings as found (marking twice is harmless); other users and signed-out
visitors cannot; invalid edits are rejected without changing the record;
missing listings return 404; "My listings" shows only the user's own listings,
newest first with a stable tie-break; and database failures keep the record
unchanged and show a friendly error.

### Listing detail tests

File: [tests/test_listing_detail.py](tests/test_listing_detail.py).

These tests cover US8: catalog entries link to a stable detail page, the
page shows the listing's current status, signed-out visitors are redirected
to login, and a missing or deleted listing shows a helpful 404 page.

### Pagination tests

File: [tests/test_pagination.py](tests/test_pagination.py).

These tests cover US10: at most 10 listings per page (boundary cases at 10
and 11 listings), previous/next controls on the first, middle, and last pages,
newest-first order with a stable tie-break so no listing repeats or is
skipped, search and filters preserved in page links, invalid page values
(HTTP 400) and out-of-range pages (HTTP 404) with a link back to page one,
and the empty catalog.

### Bookmark tests

File: [tests/test_bookmarks.py](tests/test_bookmarks.py).

These tests cover US11: saving a listing, repeated saves without duplicates,
persistence after logging out and back in, current listing data on the
bookmarks page, removing a bookmark without deleting the listing, users being
unable to view or remove another user's bookmark, login protection, saving a
missing listing, and bookmarks being removed when their listing is deleted.

Manual end-to-end checks of US8, US10, and US11 were also run against the
Docker Compose PostgreSQL database; temporary test records were removed.

### Generate coverage

```powershell
.\.venv\Scripts\python.exe -m coverage run --source=src -m pytest -q
.\.venv\Scripts\python.exe -m coverage report -m
.\.venv\Scripts\python.exe -m coverage html
```

Open [htmlcov/index.html](htmlcov/index.html) locally in a browser. Keep the
complete generated report, including its styles, scripts, icons, and source
pages. Keep `.coverage` and Python cache files out of version control.

## Team workflow

Use a separate branch for each task and open a pull request into `dev`.
Have another teammate review the change before merging. Run the tests and
Flake8 before opening the PR and again after integrating conflicting changes.
Merge reviewed, tested release checkpoints from `dev` into protected `main`.

Scrum notes are in [scrum/](scrum/). Record actual discussions, decisions,
review outcomes, and dates. Leave future ceremonies pending until they occur.
The course assignment requires at least two sprints, ceremony records,
a final progress report, and individual self/team evaluations.

The assignment specifies a public repository under the `msu-denver`
organization. Confirm the team's repository location with the instructor;
the current repository is under `Barlos1233`.
