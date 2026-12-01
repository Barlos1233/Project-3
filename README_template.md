# Campus Lost & Found — Project Plan

## Mission

Campus Lost & Found provides students, faculty, and staff with a centralized
platform to report, locate, and recover lost belongings on campus. Users can
create lost item listings, browse reported items, and update listing status
when items are found.

## Planned capabilities

- Register, log in, and log out.
- Create lost item listings and browse the campus catalog.
- Edit or delete listings owned by the signed-in user.
- Mark owned listings as found.
- Store accounts and listings in PostgreSQL and display each listing's status.

These are project requirements and planned capabilities; implementation is
not yet complete.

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
    end
    CampusUser --- Register
    CampusUser --- Auth
    CampusUser --- Browse
    CampusUser --- Create
    CampusUser --- Manage
    CampusUser --- Found
```

PlantUML source: [uml/use-case.wsd](uml/use-case.wsd).

## User stories

### US1: Register an account (Required)

As a campus member, I want to register an account so that I can create and
manage lost item listings.

Acceptance criteria:

1. A user can register using a name, email, and password.
2. The email must be unique.
3. All required fields must be completed.
4. Passwords must be stored securely using hashing.
5. Successful registration redirects the user to the login page.
6. Invalid registration displays an appropriate error message.

### US2: Log in and log out (Required)

As a registered user, I want to log in and log out so that I can securely
manage my listings.

Acceptance criteria:

1. Users can log in using a valid email and password.
2. Incorrect credentials display an error.
3. Successful login redirects the user to the homepage.
4. Users can log out of their accounts.
5. Unauthenticated users cannot create or modify listings.

### US3: Create a lost item listing (Required)

As a registered user, I want to create a lost item listing so that other
campus members can help locate my belongings.

Acceptance criteria:

1. Logged-in users can access a listing creation form.
2. Users can enter an item name, description, category, location, and date lost.
3. Required fields cannot be empty.
4. The listing is stored in the database.
5. New listings automatically receive a status of "Lost."
6. The listing appears in the campus catalog.

### US4: Browse lost item listings (Required)

As a campus member, I want to browse lost item listings so that I can identify
missing belongings.

Acceptance criteria:

1. Users can view all published listings.
2. Each listing displays the item name, description, location, category, and date lost.
3. Each listing displays whether the item is lost or found.
4. Listings are displayed from newest to oldest.
5. An appropriate message is displayed when no listings exist.

### US5: Edit and delete a listing (Required)

As a registered user, I want to edit or delete my lost item listings so that I
can correct information or remove unnecessary listings.

Acceptance criteria:

1. Users can view their own listings.
2. Users can edit information in their own listings.
3. Changes are saved in the database.
4. Users can delete their own listings.
5. Users cannot edit or delete listings belonging to another user.

### US6: Mark an item as found (Required)

As a registered user, I want to mark my lost item as found so that other
campus members know it is no longer missing.

Acceptance criteria:

1. Users can mark their own lost items as found.
2. The item status changes from "Lost" to "Found."
3. The updated status is saved in the database.
4. The catalog displays the updated status.
5. Users cannot change the status of another user's listings.

## Product backlog

Business value is on the provided 1–10 scale. The priority scores below are
the team's proposed planning values; dependencies take precedence when
scheduling work.

| ID | User story | Type | Business value | Story points | Dependencies | Priority |
| --- | --- | --- | ---: | ---: | --- | ---: |
| US1 | Register account | Required | 10 | 3 | None | 10 |
| US2 | Log in and log out | Required | 10 | 3 | US1 | 9 |
| US3 | Create a lost item listing | Required | 10 | 3 | US2 | 8 |
| US4 | Browse lost item listings | Required | 9 | 2 | US3 | 7 |
| US5 | Edit and delete a listing | Required | 8 | 3 | US2, US3 | 6 |
| US6 | Mark an item as found | Required | 9 | 2 | US2, US3 | 7 |
| **Total** |  |  |  | **16** |  |  |

## Sprint plan

The sprint assignments below are the proposed plan. Team capacity and sprint
dates still need to be confirmed in the planning ceremonies.

| Sprint | Sprint goal | Stories in dependency order | Planned points | Points remaining |
| --- | --- | --- | ---: | ---: |
| Sprint 1 | Establish registration, authentication, and lost-item reporting. Set up GitHub, Docker, the database, and basic HTML templates. | US1 (3), US2 (3), US3 (3) | 9 | 7 |
| Sprint 2 | Complete catalog functionality, listing management, testing, and deployment. Use spare capacity for optional stories if agreed. | US4 (2), US5 (3), US6 (2) | 7 | 0 |

Planned remaining-story-point sequence: project start 16, after Sprint 1 7,
after Sprint 2 0. Replace or supplement this plan with actual progress as the
sprints occur. The existing burndown workbook is [burndown.xlsx](burndown.xlsx).

## Diagrams

### Listing creation sequence

The sequence diagram documents the intended flow for US3. It represents the
planned three-layer design, not implemented behavior.

```mermaid
sequenceDiagram
    actor User
    participant UI as Presentation (route/form)
    participant Service as Business logic
    participant Repository as Data access
    participant DB as PostgreSQL
    User->>UI: Submit listing details
    UI->>Service: Validate and create listing
    Service->>Repository: Save listing for owner
    Repository->>DB: Insert listing
    DB-->>Repository: Created listing
    Repository-->>Service: Listing
    Service-->>UI: Creation result
    UI-->>User: Show catalog with new listing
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

## Planned application structure

```text
src/
  app.py                 Application initialization
  models.py              User and Listing domain/database models
  routes.py              Presentation layer / HTTP routes
  services.py            Business rules and ownership checks
  repositories.py        Database access
  templates/             base, index, register, login, create_listing,
                         edit_listing, my_listings
  static/style.css
tests/
  test_whitebox.py
  test_blackbox.py
uml/
scrum/
htmlcov/
```

The application is planned as a Flask presentation layer, a business-logic
service layer, and a repository/data-access layer backed by PostgreSQL. These
are planned responsibilities; the user-story features have not been
implemented yet.

## Planned routes

| Method | Route | Purpose |
| --- | --- | --- |
| GET | `/` | Display the catalog |
| GET, POST | `/register` | Register an account |
| GET, POST | `/login` | Authenticate a user |
| POST | `/logout` | Log out |
| GET, POST | `/listings/create` | Create a listing |
| GET | `/my-listings` | Display the user's listings |
| GET, POST | `/listings/<id>/edit` | Edit an owned listing |
| POST | `/listings/<id>/delete` | Delete an owned listing |
| POST | `/listings/<id>/found` | Mark an owned listing as found |

## Planned data model

| Model | Attribute | Type | Purpose |
| --- | --- | --- | --- |
| User | `id` | Integer | Unique user ID |
| User | `name` | String | User's name |
| User | `email` | String | Unique login email |
| User | `password_hash` | String | Securely stored password hash |
| User | `created_at` | DateTime | Account creation date |
| Listing | `id` | Integer | Unique listing ID |
| Listing | `user_id` | Integer | Listing owner's user ID |
| Listing | `title` | String | Name of lost item |
| Listing | `description` | Text | Description of the item |
| Listing | `category` | String | Type of item |
| Listing | `location` | String | Last known campus location |
| Listing | `date_lost` | Date | Date item was lost |
| Listing | `status` | String | Lost or Found |
| Listing | `created_at` | DateTime | Listing creation date |
| Listing | `updated_at` | DateTime | Last modification date |

One user may own zero or more listings. Each listing belongs to exactly one
user.

## Testing plan

The required white-box and black-box tests are planned for listing behavior,
not registration or authentication. Their outcomes should be filled in after
the behavior is implemented and tested.

### White-box: `test_mark_listing_found`

Purpose: verify the internal business logic that changes an item's status.

| Case | Expected result | Actual result |
| --- | --- | --- |
| Owner marks a lost item as found | Status changes to Found | Not run |
| Another user attempts to mark it found | Operation is rejected | Not run |
| Listing does not exist | Appropriate error is returned | Not run |

### Black-box: `test_create_lost_listing`

Purpose: verify listing creation through the application interface without
relying on internal implementation details.

| Case | Expected result | Actual result |
| --- | --- | --- |
| Submit valid item information | Listing appears in the catalog | Not run |
| Submit an empty item name | Validation error appears | Not run |
| Submit an empty description | Validation error appears | Not run |

When implemented, generate coverage with:

```powershell
python -m coverage run --source=src -m pytest
python -m coverage report
python -m coverage html
```

The HTML report will be written to `htmlcov/`. Current scaffold tests do not
measure coverage of the planned user stories.

## Technology plan

Python, Flask, Flask-SQLAlchemy, Werkzeug password hashing, PostgreSQL,
psycopg, HTML, CSS, Jinja2, Docker, Docker Compose, pytest, Coverage.py,
Flake8, and GitHub.

## Run the scaffold

The current app is a scaffold and does not implement the user stories.
Install dependencies and run the existing scaffold test:

```powershell
python -m pip install -r requirements.txt
python -m pytest
```

Start the planned Docker Compose services with `docker compose up --build`.
The PostgreSQL service and app environment are provided as development
infrastructure; database-backed application behavior remains to be built.

## Scrum and repository workflow

Sprint planning and ceremony notes are kept under [scrum/](scrum/). Document
actual dates, participants, decisions, outcomes, and blockers during each
ceremony; do not treat proposed plans as completed work. The project intends
to use `main` for stable releases and `dev` for ongoing development. Protect
`main` and require peer review in the repository settings.
