# Contributing

## Principles
- Clean code, small functions, obvious naming.
- Prefer composition over inheritance.
- DRY, but do not over-abstract.
- Treat network I/O as unreliable: timeouts, retries, clear errors.

## Quality bar
Before merging into `dev`:
- `pytest`
- `ruff check .`
- `ruff format .`

## Running locally
```bash
cd /home/ghost/workspace/personal_projects/news_atlas
python3 -m venv .venv
. .venv/bin/activate
pip install -e .

ruff check .
ruff format .
pytest
```
