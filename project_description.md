---
title: "Ballot-System — Detailed Project Description"
subtitle: "A Secure, Role-Based Electronic Voting Platform"
author: "TE Project"
date: "April 2026"
---

# Ballot-System — Detailed Project Description

## 1. Project Overview

**Ballot-System** is a **secure, role-based, electronic voting platform** designed for private organizations to conduct fair and transparent internal elections. It provides a complete end-to-end workflow — from organization and election creation, through candidate registration, to anonymous vote casting and real-time result tracking.

The system is built as a **TE (Third-Year Engineering) Project** and demonstrates real-world concepts such as cryptographic voter anonymity, role-based access control (RBAC), JWT authentication, and a clean layered architecture.

---

## 2. Use Case Diagram

The following diagram illustrates the interactions between the four system actors and the core functionalities of the platform.

### Actors

| Actor | Description |
|---|---|
| **Voter** | A registered user who can browse elections and cast anonymous votes |
| **Election Manager** | Manages elections — creates, configures candidates, activates, and closes |
| **Org Admin** | Manages organizations and oversees elections within them |
| **Super Admin** | Full system access — manages all users, roles, organizations, and elections |

### Use Case Diagram

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│                          Secure Voting Platform (System)                            │
│                                                                                     │
│                                                                                     │
│   ┌─────────────────────────────────────────────────────────┐                       │
│   │               Authentication Module                     │                       │
│   │                                                         │                       │
│   │   (UC-1) Register Account                               │                       │
│   │   (UC-2) Login                                          │                       │
│   │   (UC-3) Refresh Token                                  │                       │
│   │   (UC-4) Change Password                                │                       │
│   │   (UC-5) View Profile                                   │                       │
│   └─────────────────────────────────────────────────────────┘                       │
│                                                                                     │
│   ┌─────────────────────────────────────────────────────────┐                       │
│   │               Election Module                           │                       │
│   │                                                         │                       │
│   │   (UC-6)  View Elections List                           │                       │
│   │   (UC-7)  View Election Details                         │                       │
│   │   (UC-8)  Create Election                               │                       │
│   │   (UC-9)  Edit Election (Draft)                         │                       │
│   │   (UC-10) Add Candidate                                 │                       │
│   │   (UC-11) Remove Candidate                              │                       │
│   │   (UC-12) Activate Election                             │                       │
│   │   (UC-13) Close Election                                │                       │
│   │   (UC-14) Delete Election                               │                       │
│   └─────────────────────────────────────────────────────────┘                       │
│                                                                                     │
│   ┌─────────────────────────────────────────────────────────┐                       │
│   │               Voting Module                             │                       │
│   │                                                         │                       │
│   │   (UC-15) Cast Vote                                     │                       │
│   │       └── «include» Generate Anonymous Token            │                       │
│   │       └── «include» Check Duplicate Vote                │                       │
│   │   (UC-16) Check Vote Status                             │                       │
│   │   (UC-17) View Election Results                         │                       │
│   └─────────────────────────────────────────────────────────┘                       │
│                                                                                     │
│   ┌─────────────────────────────────────────────────────────┐                       │
│   │               Organization Module                       │                       │
│   │                                                         │                       │
│   │   (UC-18) Create Organization                           │                       │
│   │   (UC-19) View Organizations                            │                       │
│   │   (UC-20) Update Organization                           │                       │
│   │   (UC-21) Delete Organization                           │                       │
│   └─────────────────────────────────────────────────────────┘                       │
│                                                                                     │
│   ┌─────────────────────────────────────────────────────────┐                       │
│   │               User Management Module                    │                       │
│   │                                                         │                       │
│   │   (UC-22) View All Users                                │                       │
│   │   (UC-23) Assign Role to User                           │                       │
│   │   (UC-24) Remove Role from User                         │                       │
│   │   (UC-25) Deactivate/Activate User                      │                       │
│   └─────────────────────────────────────────────────────────┘                       │
│                                                                                     │
└─────────────────────────────────────────────────────────────────────────────────────┘


Actors & Their Use Cases:

    ┌──────┐
    │Voter │
    └──┬───┘
       │
       ├──── (UC-1) Register Account
       ├──── (UC-2) Login
       ├──── (UC-3) Refresh Token
       ├──── (UC-4) Change Password
       ├──── (UC-5) View Profile
       ├──── (UC-6) View Elections List
       ├──── (UC-7) View Election Details
       ├──── (UC-15) Cast Vote ─────── «include» → Generate Anonymous Token
       │                      └────── «include» → Check Duplicate Vote
       ├──── (UC-16) Check Vote Status
       ├──── (UC-17) View Election Results
       └──── (UC-19) View Organizations


    ┌──────────────────┐
    │Election Manager  │ (inherits all Voter use cases)
    └──┬───────────────┘
       │
       ├──── (UC-8)  Create Election
       ├──── (UC-9)  Edit Election (Draft)
       ├──── (UC-10) Add Candidate
       ├──── (UC-11) Remove Candidate
       ├──── (UC-12) Activate Election ─── «extend» → Validate Min Candidates (≥2)
       └──── (UC-13) Close Election


    ┌───────────┐
    │ Org Admin │ (inherits all Election Manager use cases)
    └──┬────────┘
       │
       ├──── (UC-14) Delete Election (Closed Only)
       ├──── (UC-18) Create Organization
       ├──── (UC-20) Update Organization
       ├──── (UC-21) Delete Organization (Own Only)
       └──── (UC-22) View All Users


    ┌─────────────┐
    │ Super Admin │ (inherits all Org Admin use cases)
    └──┬──────────┘
       │
       ├──── (UC-21) Delete Organization (Any)
       ├──── (UC-23) Assign Role to User
       ├──── (UC-24) Remove Role from User
       └──── (UC-25) Deactivate/Activate User
```

### Use Case Descriptions (Key Use Cases)

| ID | Use Case | Pre-condition | Post-condition | Primary Actor |
|---|---|---|---|---|
| UC-1 | Register Account | User not registered | Account created with VOTER role | Voter |
| UC-2 | Login | Valid credentials exist | JWT access + refresh tokens issued | All |
| UC-8 | Create Election | Org exists, user has admin/manager role | Election created in DRAFT status | Election Manager |
| UC-12 | Activate Election | Election in DRAFT, ≥2 candidates | Election status → ACTIVE | Election Manager |
| UC-15 | Cast Vote | Election ACTIVE, within time window, not yet voted | Anonymous vote recorded | Voter |
| UC-17 | View Results | Election status is CLOSED | Vote counts per candidate displayed | All |
| UC-23 | Assign Role | Target user exists, role is valid | Role assigned to user | Super Admin |

### Include & Extend Relationships

| Relationship | Base Use Case | Included/Extended Use Case | Description |
|---|---|---|---|
| **«include»** | Cast Vote (UC-15) | Generate Anonymous Token | HMAC token is always generated from emp_id + election_id |
| **«include»** | Cast Vote (UC-15) | Check Duplicate Vote | System always checks if hashed token already exists |
| **«extend»** | Activate Election (UC-12) | Validate Min Candidates | System validates ≥2 candidates before allowing activation |
| **«extend»** | Delete Organization (UC-21) | Check Ownership | Non-super-admins can only delete orgs they created |

---

## 3. Tech Stack

| Layer | Technology | Purpose |
|---|---|---|
| **Backend Framework** | FastAPI (Python) | High-performance async API server |
| **ORM** | SQLAlchemy 2.x | Database modeling & queries |
| **Database** | SQLite (dev) / PostgreSQL (prod) | Persistent data storage |
| **Migrations** | Alembic | Schema version control |
| **Authentication** | JWT (python-jose) | Access & refresh token auth |
| **Password Hashing** | bcrypt | Secure password storage |
| **Validation** | Pydantic v2 | Request/response schema validation |
| **Configuration** | pydantic-settings + python-dotenv | Environment-based config |
| **Production Server** | Gunicorn + Uvicorn | ASGI deployment |
| **Frontend** | HTML5, CSS3, Vanilla JavaScript | User interface |

---

## 4. Architecture

The project follows a **clean, layered architecture** with clear separation of concerns:

```
┌──────────────────────────────────────────┐
│    Frontend (HTML + CSS + JavaScript)    │
└──────────────────┬───────────────────────┘
                   │ HTTP / REST API
┌──────────────────▼───────────────────────┐
│       API Layer (FastAPI Routers)        │
│  auth_routes · election_routes · etc.    │
└──────────────────┬───────────────────────┘
                   │
┌──────────────────▼───────────────────────┐
│      Service Layer (Business Logic)      │
│  AuthService · ElectionService · etc.    │
└──────────────────┬───────────────────────┘
                   │
┌──────────────────▼───────────────────────┐
│     Repository Layer (Data Access)       │
│  UserRepo · ElectionRepo · VoteRepo     │
└──────────────────┬───────────────────────┘
                   │
┌──────────────────▼───────────────────────┐
│   Database (SQLAlchemy ORM + SQLite)     │
└──────────────────────────────────────────┘

    Cross-Cutting: Core Layer
    (Security, Config, RBAC Dependencies)
```

### Layer Responsibilities

| Layer | Directory | Role |
|---|---|---|
| **API (Routes)** | `app/api/` | Accepts HTTP requests, validates input via Pydantic schemas, delegates to services |
| **Services** | `app/services/` | Contains all business rules, validations, and orchestration logic |
| **Repositories** | `app/repositories/` | Pure data access — CRUD operations on the database via SQLAlchemy |
| **Models** | `app/models/` | SQLAlchemy ORM table definitions |
| **Schemas** | `app/schemas/` | Pydantic models for request/response serialization |
| **Core** | `app/core/` | Cross-cutting concerns — config, DB setup, JWT security, RBAC dependencies |
| **Frontend** | `frontend/` | Static HTML pages, CSS styles, and JavaScript for the UI |

---

## 5. Database Schema

The system uses **6 database tables** with foreign-key relationships:

### Entity-Relationship Diagram

```
┌─────────────┐       ┌──────────────┐       ┌─────────────┐
│    USERS    │       │  USER_ROLES  │       │    ROLES    │
├─────────────┤       ├──────────────┤       ├─────────────┤
│ id (PK)     │──┐    │ id (PK)      │    ┌──│ id (PK)     │
│ email (UK)  │  ├───▶│ user_id (FK) │    │  │ name (UK)   │
│ emp_id (UK) │  │    │ role_id (FK) │◀───┘  └─────────────┘
│ password_   │  │    └──────────────┘
│   hash      │  │
│ full_name   │  │    ┌───────────────┐      ┌──────────────┐
│ is_active   │  ├───▶│ ORGANIZATIONS │      │  ELECTIONS   │
│ created_at  │  │    ├───────────────┤      ├──────────────┤
└─────────────┘  │    │ id (PK)      │──┐   │ id (PK)      │
                 │    │ name         │  ├──▶│ org_id (FK)  │
                 ├───▶│ created_by   │  │   │ title        │
                 │    │ description  │  │   │ description  │
                 │    │ created_at   │  │   │ start_time   │
                 │    └───────────────┘  │   │ end_time     │
                 │                       │   │ status       │
                 └──────────────────────▶│ created_by   │
                                         │   │ created_at   │
                                         │   └──────┬───────┘
                                         │          │
                              ┌──────────┘          │
                              │                     │
                    ┌─────────▼──┐         ┌────────▼───────┐
                    │ CANDIDATES │         │     VOTES      │
                    ├────────────┤         ├────────────────┤
                    │ id (PK)    │◀──┐     │ id (PK)        │
                    │ elect_id   │   │     │ election_id    │
                    │ name       │   ├─────│ candidate_id   │
                    │ description│   │     │ hashed_voter_  │
                    │ created_at │   │     │   token (UK)   │
                    └────────────┘   │     │ created_at     │
                                     │     └────────────────┘
```

### Table Details

**USERS**
- `id` — UUID v4 primary key
- `email` — Unique, indexed
- `emp_id` — Optional unique employee identifier (for duplicate vote prevention)
- `password_hash` — bcrypt-hashed password
- `full_name` — Display name
- `is_active` — Account status flag
- `created_at` — UTC timestamp

**ROLES** — System roles: `SUPER_ADMIN`, `ORG_ADMIN`, `ELECTION_MANAGER`, `VOTER`

**USER_ROLES** — Many-to-many junction table linking users to roles

**ORGANIZATIONS** — Named entities that host elections, created by admin users

**ELECTIONS** — Voting events with title, time window, and lifecycle status (`draft` → `active` → `closed`)

**CANDIDATES** — Individuals standing for election, linked to a specific election

**VOTES** — Anonymous vote records using hashed HMAC tokens instead of user IDs

### Key Design Decisions

- **UUIDs as primary keys** — All entity IDs are UUID v4 strings for global uniqueness
- **Employee ID (`emp_id`)** — Optional unique identifier that ties a voter to their real-world identity for duplicate prevention
- **Anonymous votes** — The `votes` table stores a `hashed_voter_token` (HMAC-SHA256) instead of a direct `user_id`, making it **cryptographically impossible** to trace a vote back to a voter

---

## 6. Role-Based Access Control (RBAC)

The system defines **4 hierarchical roles**, seeded on startup:

| Role | Permissions |
|---|---|
| **SUPER_ADMIN** | Full system access — manage orgs, elections, users, assign roles |
| **ORG_ADMIN** | Create/manage organizations and their elections |
| **ELECTION_MANAGER** | Create/manage elections, add candidates, activate/close elections |
| **VOTER** | Default role — can view elections, cast votes, view results |

Roles are enforced via the `require_role()` dependency factory in `dependencies.py`, which intercepts every protected endpoint and checks the authenticated user's roles against the allowed set.

---

## 7. Authentication & Security

### Authentication Flow

```
  User (Browser)                API Server                   Database
       │                            │                           │
       │  POST /api/auth/login      │                           │
       │  {email, password}         │                           │
       │───────────────────────────▶│                           │
       │                            │  Lookup user by email     │
       │                            │──────────────────────────▶│
       │                            │◀──────────────────────────│
       │                            │                           │
       │                            │  bcrypt.checkpw(          │
       │                            │    password, hash)        │
       │                            │                           │
       │                            │  Generate JWT access_token│
       │                            │  (15 min expiry)          │
       │                            │                           │
       │                            │  Generate JWT refresh_    │
       │                            │  token (7 day expiry)     │
       │                            │                           │
       │  {access_token,            │                           │
       │   refresh_token}           │                           │
       │◀───────────────────────────│                           │
       │                            │                           │
       │  --- Subsequent Requests --│--                         │
       │  Authorization: Bearer     │                           │
       │  <access_token>            │                           │
       │───────────────────────────▶│  Decode JWT, verify user  │
       │                            │──────────────────────────▶│
       │  Response data             │◀──────────────────────────│
       │◀───────────────────────────│                           │
```

### Security Mechanisms

| Mechanism | Implementation |
|---|---|
| **Password Hashing** | bcrypt with auto-generated salt |
| **JWT Access Tokens** | HS256-signed, 15-minute expiry |
| **JWT Refresh Tokens** | Separate secret key, 7-day expiry |
| **Vote Anonymity** | HMAC-SHA256 token → SHA256 hash stored |
| **RBAC** | Dependency-injection based role checker |
| **CORS** | Configurable middleware (open in dev) |
| **FK Enforcement** | SQLite PRAGMA `foreign_keys=ON` |

### Vote Anonymity — How It Works

This is the most critical security feature. The system ensures **voter anonymity** while **preventing duplicate votes**:

1. When a voter casts a vote, the system generates a **deterministic HMAC token** from `(user_identifier + election_id)` using a server-side secret key
2. This HMAC token is then **SHA256-hashed** before storage
3. The `votes` table stores only the `hashed_voter_token` — **never the user ID**
4. A unique constraint on `(election_id, hashed_voter_token)` prevents the same user from voting twice
5. If the user has an `emp_id`, that is used as the identifier (preventing multi-account abuse)

> **IMPORTANT:** This is a **two-layer hashing** scheme: `HMAC(secret, user:election) → SHA256(hmac_output)`. Even if the database is compromised, an attacker cannot determine which user cast which vote without the server-side HMAC secret.

---

## 8. API Endpoints

### Authentication (`/api/auth`)

| Method | Endpoint | Access | Description |
|---|---|---|---|
| `POST` | `/api/auth/register` | Public | Register new user (auto-assigned VOTER role) |
| `POST` | `/api/auth/login` | Public | Login → returns access + refresh tokens |
| `POST` | `/api/auth/refresh` | Public | Exchange refresh token for new token pair |
| `GET` | `/api/auth/me` | Authenticated | Get current user profile with roles |

### Users (`/api/users`)

| Method | Endpoint | Access | Description |
|---|---|---|---|
| `GET` | `/api/users/` | SUPER_ADMIN, ORG_ADMIN | List all users |
| `PUT` | `/api/users/{id}/roles` | SUPER_ADMIN | Assign a role to a user |
| `GET` | `/api/users/emp/{emp_id}` | SUPER_ADMIN, ORG_ADMIN | Lookup user by employee ID |
| `DELETE` | `/api/users/{id}/roles/{role}` | SUPER_ADMIN | Remove a role from a user |

### Organizations (`/api/organizations`)

| Method | Endpoint | Access | Description |
|---|---|---|---|
| `POST` | `/api/organizations/` | SUPER_ADMIN, ORG_ADMIN | Create organization |
| `GET` | `/api/organizations/` | Authenticated | List all organizations |
| `GET` | `/api/organizations/mine` | Authenticated | List user's own organizations |
| `GET` | `/api/organizations/{id}` | Authenticated | Get organization details |
| `DELETE` | `/api/organizations/{id}` | SUPER_ADMIN, ORG_ADMIN | Delete organization |

### Elections (`/api/elections`)

| Method | Endpoint | Access | Description |
|---|---|---|---|
| `POST` | `/api/elections/` | Admin / Manager | Create election (draft) |
| `GET` | `/api/elections/` | Authenticated | List all elections |
| `GET` | `/api/elections/{id}` | Authenticated | Get election details |
| `PUT` | `/api/elections/{id}` | Admin / Manager | Update draft election |
| `PUT` | `/api/elections/{id}/activate` | Admin / Manager | Activate (needs ≥2 candidates) |
| `PUT` | `/api/elections/{id}/close` | Admin / Manager | Close active election |
| `DELETE` | `/api/elections/{id}` | SUPER_ADMIN, ORG_ADMIN | Delete closed election |
| `POST` | `/api/elections/{id}/candidates` | Admin / Manager | Add candidate (draft only) |
| `GET` | `/api/elections/{id}/candidates` | Authenticated | List candidates |
| `DELETE` | `/api/elections/candidates/{id}` | Admin / Manager | Remove candidate (draft only) |

### Voting (`/api/vote`)

| Method | Endpoint | Access | Description |
|---|---|---|---|
| `POST` | `/api/vote/` | Authenticated | Cast an anonymous vote |
| `GET` | `/api/vote/results/{election_id}` | Authenticated | Get results (closed elections only) |
| `GET` | `/api/vote/status/{election_id}` | Authenticated | Check if current user already voted |

### Utility

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Redirects to login page |
| `GET` | `/api/health` | Health check |

---

## 9. Election Lifecycle

Elections follow a strict **state machine** with defined transitions:

```
                    ┌─────────────────────────────────┐
                    │                                 │
                    ▼                                 │
  [Create] ──▶ [ DRAFT ] ──────────────────────────┐ │
                  │  ▲                              │ │
                  │  │  Add/Remove Candidates       │ │
                  │  │  Edit Details                 │ │
                  │  └──────────────────────────────┘ │
                  │                                   │
                  │  Activate (requires ≥2 candidates)│
                  ▼                                   │
              [ ACTIVE ] ◀────────────────────────────┘
                  │  ▲
                  │  │  Voters Cast Votes
                  │  │  (within time window)
                  │  └────────────────────
                  │
                  │  Close Election
                  ▼
              [ CLOSED ]
                  │
                  │  Results visible
                  │  Delete (optional)
                  ▼
               [END]
```

### Validation Rules

- **Draft → Active**: Requires at least 2 candidates
- **Active elections**: Votes are only accepted when `start_time ≤ now ≤ end_time`
- **Results**: Only viewable after election status is `closed`
- **Deletion**: Only `closed` elections can be deleted
- **Candidates**: Can only be added/removed while election is in `draft` status

---

## 10. Frontend Pages

The frontend is a set of **static HTML pages** served via FastAPI's `StaticFiles` mount at `/static/`. Each page has dedicated JavaScript for API interaction.

| Page | File | Purpose |
|---|---|---|
| **Login** | `login.html` | User authentication with email/password |
| **Voter Registration** | `voter-registration.html` | New user sign-up with employee ID |
| **Dashboard** | `dashboard.html` | Main hub — role-aware overview of elections & stats |
| **Elections List** | `elections.html` | Browse all available elections |
| **Create Election** | `create-election.html` | Form for admins/managers to create elections |
| **Manage Election** | `manage-election.html` | Add candidates, activate, close elections |
| **Vote** | `vote.html` | Cast vote interface for active elections |
| **Results** | `results.html` | View election results with vote counts |

### Frontend JavaScript Modules

| Module | File | Responsibility |
|---|---|---|
| **API Client** | `js/api.js` | Centralized HTTP client with token management and auto-refresh |
| **Auth Handler** | `js/auth.js` | Login/register forms, token storage in `localStorage` |
| **Election Handler** | `js/election.js` | Election CRUD, candidate management UI logic |
| **Vote Handler** | `js/vote.js` | Vote casting, duplicate check, results display |

---

## 11. Application Startup & Seeding

When the application starts (defined in `main.py`), the following happens automatically:

1. **Table creation** — `Base.metadata.create_all()` ensures all SQLAlchemy models have corresponding tables
2. **Soft migration** — Checks if the `emp_id` column exists on the `users` table; adds it via `ALTER TABLE` if missing (for dev environments without Alembic)
3. **Role seeding** — Creates the 4 system roles (`SUPER_ADMIN`, `ORG_ADMIN`, `ELECTION_MANAGER`, `VOTER`) if they don't already exist
4. **Super Admin seeding** — Creates a default admin account (`admin@votingplatform.com` / `Admin@123456`) with the `SUPER_ADMIN` role

---

## 12. Complete Data Flow — Casting a Vote

Here is the full end-to-end flow when a voter casts a vote:

```
  Voter Browser              FastAPI Server           VoteService            Security Module          Database
       │                          │                       │                       │                     │
       │  POST /api/vote/         │                       │                       │                     │
       │  {election_id,           │                       │                       │                     │
       │   candidate_id}          │                       │                       │                     │
       │  + Bearer Token          │                       │                       │                     │
       │─────────────────────────▶│                       │                       │                     │
       │                          │  Decode JWT           │                       │                     │
       │                          │  extract user_id      │                       │                     │
       │                          │──────────────────────▶│                       │                     │
       │                          │                       │  Get election by ID   │                     │
       │                          │                       │────────────────────────────────────────────▶│
       │                          │                       │◀────────────────────────────────────────────│
       │                          │                       │                       │                     │
       │                          │                       │  ✓ status == "active" │                     │
       │                          │                       │  ✓ within time window │                     │
       │                          │                       │  ✓ candidate valid    │                     │
       │                          │                       │                       │                     │
       │                          │                       │  Get user (emp_id?)   │                     │
       │                          │                       │────────────────────────────────────────────▶│
       │                          │                       │◀────────────────────────────────────────────│
       │                          │                       │                       │                     │
       │                          │                       │  generate_vote_token  │                     │
       │                          │                       │──────────────────────▶│                     │
       │                          │                       │                       │  HMAC-SHA256(       │
       │                          │                       │                       │   secret,           │
       │                          │                       │                       │   "empid:electionid"│
       │                          │                       │◀──────────────────────│  )                  │
       │                          │                       │                       │                     │
       │                          │                       │  hash_vote_token      │                     │
       │                          │                       │──────────────────────▶│                     │
       │                          │                       │                       │  SHA256(token)      │
       │                          │                       │◀──────────────────────│                     │
       │                          │                       │                       │                     │
       │                          │                       │  Check duplicate      │                     │
       │                          │                       │────────────────────────────────────────────▶│
       │                          │                       │◀────────────────────────────────────────────│
       │                          │                       │                       │                     │
       │                          │                       │  [If no duplicate]    │                     │
       │                          │                       │  INSERT vote record   │                     │
       │                          │                       │────────────────────────────────────────────▶│
       │                          │                       │◀────────────────────────────────────────────│
       │                          │                       │                       │                     │
       │  200 OK                  │◀──────────────────────│                       │                     │
       │  "Vote cast successfully"│                       │                       │                     │
       │◀─────────────────────────│                       │                       │                     │
```

---

## 13. Project File Structure

```
Ballot-system-TEProject-main/
├── README.md                          # Project overview
├── requirements.txt                   # Python dependencies (FastAPI, SQLAlchemy, bcrypt, etc.)
│
├── app/                               # Backend application
│   ├── __init__.py
│   ├── main.py                        # FastAPI entry point, startup seeding
│   │
│   ├── api/                           # API Layer — Route handlers
│   │   ├── auth_routes.py             #   Auth (register, login, refresh, me)
│   │   ├── election_routes.py         #   Election CRUD + candidates + voters
│   │   ├── organization_routes.py     #   Organization CRUD
│   │   ├── user_routes.py             #   User management (admin-only)
│   │   └── vote_routes.py             #   Vote casting + results
│   │
│   ├── core/                          # Core — Cross-cutting concerns
│   │   ├── config.py                  #   pydantic-settings configuration
│   │   ├── database.py                #   SQLAlchemy engine + session factory
│   │   ├── dependencies.py            #   JWT auth + RBAC dependency injection
│   │   └── security.py                #   Password hashing, JWT, HMAC vote tokens
│   │
│   ├── models/                        # Models — SQLAlchemy ORM definitions
│   │   ├── election.py                #   Election, Candidate, Voter tables
│   │   ├── organization.py            #   Organization table
│   │   ├── role.py                    #   Role, UserRole tables
│   │   ├── user.py                    #   User table
│   │   └── vote.py                    #   Vote table (anonymous)
│   │
│   ├── repositories/                  # Repositories — Data access layer
│   │   ├── election_repository.py     #   Election/Candidate/Voter CRUD
│   │   ├── organization_repository.py #   Organization CRUD
│   │   ├── user_repository.py         #   User/Role CRUD
│   │   └── vote_repository.py         #   Vote CRUD + results queries
│   │
│   ├── schemas/                       # Schemas — Pydantic request/response models
│   │   ├── auth_schema.py             #   Login, Token, Refresh schemas
│   │   ├── election_schema.py         #   Election, Candidate, Voter schemas
│   │   ├── organization_schema.py     #   Organization schemas
│   │   ├── user_schema.py             #   User, Role assignment schemas
│   │   └── vote_schema.py             #   Vote, Results schemas
│   │
│   └── services/                      # Services — Business logic
│       ├── auth_service.py            #   Registration, login, token refresh
│       ├── election_service.py        #   Election lifecycle, candidate mgmt
│       ├── organization_service.py    #   Organization business rules
│       └── vote_service.py            #   Vote casting + anonymity + anti-dup
│
└── frontend/                          # Frontend application
    ├── css/
    │   └── styles.css                 #   Global stylesheet (22 KB)
    ├── js/
    │   ├── api.js                     #   Centralized API client + token refresh
    │   ├── auth.js                    #   Login/register form handlers
    │   ├── election.js                #   Election management UI logic
    │   └── vote.js                    #   Vote casting + results UI
    ├── login.html                     #   Login page
    ├── voter-registration.html        #   Sign-up page
    ├── dashboard.html                 #   Main dashboard
    ├── elections.html                 #   Elections listing
    ├── create-election.html           #   Election creation form
    ├── manage-election.html           #   Election management
    ├── vote.html                      #   Vote casting interface
    └── results.html                   #   Election results display
```

---

## 14. Key Features Summary

| Feature | Description |
|---|---|
| **Secure Authentication** | JWT-based with access + refresh tokens, bcrypt password hashing |
| **Role-Based Access** | 4-tier RBAC (Super Admin → Org Admin → Election Manager → Voter) |
| **Multi-Organization** | Multiple organizations, each hosting independent elections |
| **Anonymous Voting** | HMAC + SHA256 double-hashing ensures votes cannot be traced to voters |
| **Duplicate Prevention** | 3-level check: HMAC token uniqueness, DB unique constraint, emp_id-based identity |
| **Time-Windowed Elections** | Votes only accepted within the configured start/end time window |
| **Real-Time Results** | Live vote counts visible once election is closed |
| **Election Lifecycle** | Draft → Active → Closed state machine with strict transition rules |
| **Global Voter Registration** | Register once, vote in any election — no per-election enrollment needed |
| **Health Check** | `/api/health` endpoint for monitoring |
| **Responsive Frontend** | Mobile-friendly HTML/CSS/JS interface |
