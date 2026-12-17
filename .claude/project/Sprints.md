# Sprints

Each sprint delivers part of a roadmap phase. The definition of done lives in `ROADMAP.md`
and is not repeated here. A sprint starts only when the previous one is done.

Status values: `not started`, `in progress`, `done`.

| Sprint | Phase | Deliverable | Status |
| --- | --- | --- | --- |
| S0 | 0 | `.claude` adapted and documents reviewed | done |
| S1 | 1 | Environment, `GET /health`, first test | done |
| S2 | 2 | Content models, migration and importer | not started |
| S3 | 2 | Read API and first lessons | not started |
| S4 | 3 | Attempts | not started |
| S5 | 4 | Progress and statistics | not started |
| S6 | 5 | Levels and unlocking | not started |
| S7 | 6 | Authentication | not started |
| S8 | 7 | Minimal Angular frontend | not started |

## Priority

MoSCoW, from `../docs_about_app/TRD.md` (D-017): S1 to S4 are Must, S5 is Should, S6 to
S8 are Could. Capacity is 5 to 10 hours per week.

## Way of working inside a sprint

1. One target file at a time.
2. Validate in `sandbox/`, write the blueprint in `blueprints-docs/` (D-015).
3. Leandro implements, then review and quality gate.
4. Gotchas go to `.claude/tasks/lessons.md`.
