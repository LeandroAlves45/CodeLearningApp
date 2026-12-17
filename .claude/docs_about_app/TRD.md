# CodeLearning TRD (technical requirements and priorities)

- Owner: Leandro Alves
- Status: draft v1, December 2026
- Related: `PRD.md` (what and why), `../project/*` (how), `../project/Sprints.md` (when)

This document adds priority and constraints to the PRD. It does not repeat acceptance
criteria or design: those stay in `PRD.md`, `ARCHITECTURE.md` and `DB.md`.

## 1. Context

| Item | Value |
| --- | --- |
| Time available | 5 to 10 hours per week |
| Deadline | Internship starts in January 2027 (exact day not recorded) |
| Internship stack | Python, FastAPI and SQL |
| Who implements | Leandro, by hand, from blueprints (D-013, D-015) |

## 2. Prioritisation method: MoSCoW

| Category | Meaning in this project |
| --- | --- |
| Must | Without it the app is not useful and the learning goal fails |
| Should | Important, done right after every Must, can slip if time runs out |
| Could | Done only if Must and Should are finished |
| Won't | Explicitly not done before the internship, so it does not creep in |

## 3. Functional priorities

| Priority | Requirement | Phase | Sprint |
| --- | --- | --- | --- |
| Must | FR-1 Health | 1 | S1 |
| Must | FR-2 Content import | 2 | S2 |
| Must | FR-3, FR-4, FR-5 Read API | 2 | S3 |
| Must | FR-6 Submit an attempt | 3 | S4 |
| Should | FR-7 Progress | 4 | S5 |
| Should | FR-8 Statistics, plain Python then pandas | 4 | S5 |
| Could | FR-9 Levels and unlocking | 5 | S6 |
| Could | FR-10 Authentication | 6 | S7 |
| Could | FR-11 Angular frontend, as much of it as time allows | 7 | S8 |
| Won't | Deployment, mobile, running user code, lesson editor, Redis, async (D-004, D-014) | | |

## 4. Technical requirements

| Priority | Requirement |
| --- | --- |
| Must | Layers router, service, repository, model, dto (D-005) |
| Must | PostgreSQL in Docker, also for tests (D-002) |
| Must | Schema changes only through Alembic, constraints in the database |
| Must | Every acceptance criterion of a Must requirement has a pytest test |
| Must | `ruff check`, `ruff format --check` and `pytest` pass at the end of each sprint |
| Must | No secrets in Git, `.env.example` up to date |
| Should | Google docstrings and full type annotations on all public code |
| Should | Each gotcha recorded in `tasks/lessons.md` and turned into a lesson |
| Could | Continuous integration |

Stack and versions: see PRD section 10.

## 5. Risks

| Risk | Mitigation |
| --- | --- |
| Must does not fit before the internship | Finish one sprint fully before the next, so what exists works |
| Frontend work takes time from the backend | It stays Could until every Must is done |

## 6. Open questions

1. Exact first day of the internship.
2. Whether the frontend may be done before authentication. The roadmap order says no
   today. It would need a new decision; the seeded user makes it technically possible.
