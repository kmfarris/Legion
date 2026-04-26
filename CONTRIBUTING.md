# Contributing to Legion

## Branching Model
- `master`: production-ready history.
- `dev`: integration branch for active work.
- Feature branches: `feat/<scope>-<short-desc>`
- Fix branches: `fix/<scope>-<short-desc>`

## Pull Requests
- Open PRs into `dev` for regular development.
- Promote `dev` -> `master` via release PRs.
- Fill out the PR template completely.
- Keep PRs focused and small.

## Commit Style
- Imperative mood, concise subject line.
- Explain the "why" in the body when non-trivial.

## Minimum Quality Gate
- `python -m pytest tests`
- Frontend build in `frontend/vue-cockpit`
- Security checklist in PR template completed
