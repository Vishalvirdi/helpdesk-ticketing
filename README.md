# Helpdesk Ticketing System

A simple IT helpdesk ticketing web app built with Flask and SQLite. This is a learning project: users will be able to submit support tickets, and support staff will be able to view, update and close them.

## Status

Early setup. The Flask app runs and serves a single test page. Ticket features and the SQLite database are not built yet.

## Tech stack

- Python 3.12+
- [Flask](https://flask.palletsprojects.com/) (web framework)
- SQLite (database, planned)
- [uv](https://docs.astral.sh/uv/) (Python project and dependency manager)

## Getting started

### Prerequisites

- Python 3.12 or newer
- uv. On Windows, install it in PowerShell with:

  ```powershell
  powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
  ```

### Install and run

```powershell
git clone https://github.com/Vishalvirdi/helpdesk-ticketing.git
cd helpdesk-ticketing
uv sync
uv run python app.py
```

Open http://127.0.0.1:5000 in your browser. You should see:

```
Helpdesk Ticketing System: setup works
```

Press `Ctrl+C` in the terminal to stop the server.

### Without uv

A `requirements.txt` is included for pip users:

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

## Project structure

```
helpdesk-ticketing/
├── app.py             # Flask app and routes (entry point)
├── templates/         # HTML templates (Jinja2)
├── static/            # CSS, JavaScript and images
├── pyproject.toml     # Project settings and dependencies (uv)
├── uv.lock            # Exact dependency versions (uv)
└── requirements.txt   # Dependency list for pip, exported from uv
```

## Updating dependencies

Add a package with uv, then regenerate `requirements.txt`:

```powershell
uv add <package-name>
uv export --no-hashes --format requirements-txt -o requirements.txt
```
