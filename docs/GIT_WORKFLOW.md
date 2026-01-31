# Git Workflow (News Atlas)

## Branches
- **main**: sacred / stable releases only
- **dev**: integration branch ("queen")
- **feature branches**: short-lived branches off `dev`

## Rules
1. **Never commit directly to `main`.**
2. Work happens on `dev` via feature branches.
3. A feature branch merges into `dev` only if:
   - tests pass (pytest)
   - lint passes (ruff)
   - type checks (optional later: mypy)
4. `dev` merges into `main` via Pull Request only.

## Branch naming
- `feat/<short-scope>` (new functionality)
- `fix/<short-scope>` (bug fix)
- `refactor/<short-scope>` (no behavior change)
- `docs/<short-scope>`
- `chore/<short-scope>`

Examples:
- `feat/rss-collector`
- `feat/obsidian-export`
- `fix/date-parsing`

## Commit messages (Conventional Commits)
Use: `<type>(optional-scope): <message>`

Types:
- `feat`: new feature
- `fix`: bug fix
- `refactor`: refactor only
- `docs`: documentation
- `test`: tests only
- `chore`: tooling/maintenance

Examples:
- `feat(collect): add RSS ingestion for configured sources`
- `fix(db): dedupe by canonical url`

## PR checklist
- [ ] tests pass: `pytest`
- [ ] lint pass: `ruff check .`
- [ ] format pass: `ruff format .`
- [ ] README updated if behavior changes
- [ ] docs updated for new commands/config
