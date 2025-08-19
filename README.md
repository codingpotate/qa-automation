# QA_repo

A small QA/testing project. This repo contains automated tests and helper code
developed by me. It is intentionally simple and focused.

## What it does

- Runs automated tests with `pytest` (and Selenium/Playwright if present).
- Keeps project configuration minimal and readable.

## Getting started (Windows / PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -q
```

Secrets (.env, keys) are not tracked — see `.gitignore`.

