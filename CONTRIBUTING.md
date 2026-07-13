# Contributing

Thanks for your interest in improving this project!

## Development setup
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest
```

## Guidelines
- One logical change per pull request.
- Add or update tests for any behavior change.
- Run `ruff check .` and `pytest` before pushing.
- Follow the existing module boundaries (`loader`, `cleaner`, `analyzer`, `reporter`).

## Commit style
Use conventional commits: `feat:`, `fix:`, `docs:`, `test:`, `refactor:`, `chore:`.
