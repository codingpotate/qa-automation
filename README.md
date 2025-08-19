# QA_repo

A small QA/testing project. This repo contains automated tests and helper code
developed by me. It is intentionally simple and focused.

## What it does (in plain words)

- Runs automated tests with `pytest` (and possibly Selenium/Playwright if present).
- Keeps project configuration minimal and readable.
- Includes a `.gitignore` suitable for Python test projects on Windows.

## Getting started (Windows / PowerShell)

```powershell
# 1) Create & activate a virtual environment (PowerShell)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2) Install dependencies
# If you already have a requirements.txt:
pip install -r requirements.txt
# Otherwise, install what you need and then freeze (example packages shown)
# pip install pytest selenium playwright
# playwright install  # only if you use Playwright
# pip freeze > requirements.txt

# 3) Run tests
pytest -q
```

Secrets (.env, keys) are not tracked — see `.gitignore`.

## License

Choose a license you are comfortable with (e.g. MIT) and add it here.
