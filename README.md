# Library Management System — Triage CI Demo

A small Python library-management project with **intentional bugs** for demonstrating
Triage's CI Failure Investigator. It is a test-focused demo, not a production library
system.

## Features
- Book inventory and borrowing
- Member registration
- Late-return fine calculation
- Automated tests with pytest
- GitHub Actions CI workflow

## Run locally (Windows CMD)

```cmd
py -m venv .venv
.venv\Scripts\activate.bat
py -m pip install -r requirements.txt
pytest -v --tb=short
```

The test suite is intentionally expected to report **3 failures and 2 passes**.
The failures are deliberate and should produce useful CI logs for Triage.

## Push to GitHub

1. Create an empty GitHub repository named `triage-library-management-demo`.
2. Open CMD in this extracted project folder.
3. Run:

```cmd
git init
git add .
git commit -m "Add library management CI demo"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/triage-library-management-demo.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username. GitHub Actions should run
automatically after the push. Once the workflow fails, connect this repository
inside Triage and investigate the failed run.

## Important
This project contains deliberately incorrect logic for a controlled demo.
Do not use it to manage real library records.
