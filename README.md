# System Resource Monitor

![CI Pipeline](https://github.com/maroon56789/gitactions/actions/workflows/ci.yml/badge.svg)

A lightweight Flask REST API that monitors real-time CPU and memory usage with built-in privacy filtering, automated linting, and continuous integration via GitHub Actions.

## API Endpoints

* `GET /` — Returns a welcome message and usage instructions.
* `GET /status` — Returns current CPU percentage, memory percentage, and system health status (`CHILL`, `WORKING HARD`, or `ON FIRE`).
* `GET /status?private=true` — Hides hardware metrics and returns a privacy-protected status (`HIDDEN`).

## Local Setup & Running

1. **Create and activate a virtual environment:**
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # Linux / macOS:
   source .venv/bin/activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python app.py
   ```
   The server will start at `http://127.0.0.1:5000`.

## Testing & Code Quality

Run the linter and unit test suite locally:
```bash
flake8
pytest
```