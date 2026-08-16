# BettaFits Backend

Python [Flask](https://flask.palletsprojects.com/) REST API for the BettaFits project. The server is organized around YAML configuration, environment-based secrets, structured logging, and a MySQL database service layer.

Coding conventions for this project are defined in [`ignore_contents/coding_conventions.md`](ignore_contents/coding_conventions.md).

---

## Table of contents

- [Project layout](#project-layout)
- [Prerequisites](#prerequisites)
- [Quick start](#quick-start)
- [Running the server](#running-the-server)
- [Configuration](#configuration)
- [Environment variables](#environment-variables)
- [Logging](#logging)
- [Database layer](#database-layer)
- [API](#api)
- [Dependencies](#dependencies)
- [Scripts](#scripts)

---

## Project layout

```
BettaFits-backend/
├── api/                                      # Application root (run commands from here)
│   ├── bettafits_main.py                     # Flask entry point
│   ├── config/
│   │   ├── server.yml                        # API, CORS-style allow lists, logging
│   │   └── database.yml                      # Reserved for DB config (currently empty)
│   ├── app_secrets/
│   │   ├── bettafits_secret_manager.py       # Env / .env helpers
│   │   ├── .env                              # Local secrets (do not commit)
│   │   └── .env.example                      # Template for required keys
│   ├── services/
│   │   ├── database/
│   │   │   ├── bettafits_database_service.py # Abstract DB service base class
│   │   │   └── bettafits_mysql_service.py    # MySQL implementation
│   │   ├── interaction_service/
│   │   │   └── bettafits_interaction_service.py
│   │   ├── post_service/
│   │   │   └── bettafits_post_service.py
│   │   └── user_service/
│   │       └── bettafits_user_service.py     # User domain (stub)
│   ├── routes/
│   │   ├── interaction_routes/
│   │   │   └── bettafits_interaction_routes.py
│   │   ├── post_routes/
│   │   │   └── bettafits_post_routes.py
│   │   └── user_routes/
│   │       └── bettafits_user_routes.py      # User routes (stub)
│   └── utilities/
│       ├── bettafits_utility_logger.py       # Log init, ServerLogger, file handlers
│       ├── bettafits_utility_log_styler.py   # Terminal color helpers
│       └── bettafits_utility_rc.py           # Return-code enum
├── dependencies/
│   └── requirements.txt                      # Pinned Python packages
├── ignore_contents/
│   └── coding_conventions.md                 # Naming and style rules
├── logs/
│   ├── main.log                              # INFO+ application log
│   └── error.log                             # WARN+ application log
├── set-venv-mac.sh                           # Create venv and install deps (macOS)
└── shellscripts/
    └── save-dependencies.sh                  # Freeze venv into requirements.txt
```

---

## Prerequisites

- **Python 3** (project uses a local `venv`)
- **MySQL** server reachable from the host running the API
- **PyYAML** — used by `bettafits_main.py` to load `server.yml` (add to `requirements.txt` if not already installed in your venv)

---

## Quick start

From the repository root:

```bash
# Create venv, activate it, and install dependencies
source ./set-venv-mac.sh

# Copy and edit secrets (see Environment variables)
cp api/app_secrets/.env.example api/app_secrets/.env

# Start the API (must run from api/)
cd api
python3 bettafits_main.py
```

---

## Running the server

| Item | Detail |
|------|--------|
| **Working directory** | `api/` — paths in config and logger resolve relative to `api/` and `api/utilities/` |
| **Entry point** | `python3 bettafits_main.py` |
| **Health check** | `GET /` → `{"status": 200, "message": "connection established"}` |

On startup, `bettafits_main.py`:

1. Loads `config/server.yml`
2. Reads `FLASK_ENV_TYPE` to choose debug mode (`prod` → `debug=False`, otherwise debug on)
3. Rebuilds log files from the YAML `log_file_list` and attaches handlers

**Note:** `server.yml` defines `port: 8080`, but `bettafits_main.py` currently calls `app.run(debug=debug_flag)` without passing `port` or `host`. Flask defaults apply until that wiring is added.

---

## Configuration

Configuration is split between **YAML files** (non-secret, versioned) and **environment variables** (secrets and runtime overrides).

### `api/config/server.yml`

REST API settings under `api_config.development`:

| Key | Purpose |
|-----|---------|
| `port` | Intended dev server port (`8080`) |
| `allow_list` | Allowed origins / endpoints (placeholder: `"*"`) |
| `allow_method` | Allowed HTTP methods (`GET`, `POST`) |
| `log_file_list` | Named loggers with `name`, `path`, `min_level` |

Example log entries (paths are relative to `api/utilities/` when handlers are created):

```yaml
log_file_list:
  - main_logger:
    name:       main_logger
    path:       ../../logs/main.log
    min_level:  INFO
  - error_logger:
    name:       error_logger
    path:       ../../logs/error.log
    min_level:  WARN
```

Supported `min_level` values map to Python logging: `DEBUG`, `INFO`, `WARN` / `WARNING`, `ERROR`, `CRITICAL` / `FATAL`.

Loaded by `LoadServerConfig()` in `bettafits_main.py` (default path: `./config/server.yml`).

### `api/config/database.yml`

Reserved for database connection settings. **Not wired yet** — `MySQLService` reads credentials from environment variables instead.

### `api/app_secrets/bettafits_secret_manager.py`

| Function | Behavior |
|----------|----------|
| `LoadSysVar(var, default=None)` | Read `os.getenv(var)`; optional default |
| `LoadEnvFromFile(var, abs_file_path)` | `load_dotenv` then read one key |
| `LoadFullEnvFile(abs_file_path)` | Load all non-comment `KEY=value` lines from a `.env` file into a dict |

**Important:** Call `load_dotenv` (via `LoadEnvFromFile` or exporting vars) before relying on `LoadSysVar` for values that only live in `.env`. `bettafits_main.py` uses `LoadSysVar` for `FLASK_ENV_TYPE` without loading `.env` first unless you set those variables in the shell or extend startup to load `app_secrets/.env`.

---

## Environment variables

Create `api/app_secrets/.env` from `.env.example`. Do **not** commit `.env`.

| Variable | Used by | Required | Default / notes |
|----------|---------|----------|-----------------|
| `FLASK_ENV_TYPE` | `bettafits_main.py` | No | If value contains `prod` (case-insensitive), Flask runs with `debug=False`; otherwise debug is on |
| `MYSQL_DB_USERNAME` | `MySQLService` | No | `root` |
| `MYSQL_DB_PASSWORD` | `MySQLService` | No | Hardcoded fallback in code — **set in `.env` for real use** |
| `MYSQL_DB_HOST` | `MySQLService` | No | `localhost` |
| `SERVER_LOGGER_NAME` | `GetServerLoggerName()` | No | Loaded from `.env` via `LoadEnvFromFile`; falls back to `DEV_LOGGER` |
| `MAIN_LOG_FILE` | `RmLoggerFiles()` fallback | No | `../../logs/api.log` when no YAML path is passed |

Database name is passed to `MySQLService(db_selected=...)` (constructor default: `"bettafits"`), not an env var yet.

### Suggested `.env.example`

```env
# Runtime
FLASK_ENV_TYPE=development

# Logging
SERVER_LOGGER_NAME=DEV_LOGGER

# MySQL
MYSQL_DB_USERNAME=root
MYSQL_DB_PASSWORD=your_password_here
MYSQL_DB_HOST=localhost
```

Export variables in your shell or ensure startup loads `.env` if you depend on file-based values for `LoadSysVar`.

---

## Logging

1. **Startup** (`bettafits_main.py`): reads `log_file_list` from `server.yml`, deletes existing log files, then `InitLogger()` registers file + console handlers.
2. **Application code**: use `ServerLogger(__name__)` from `utilities.bettafits_utility_logger` for `Info`, `Debug`, `Warn`, `Error` with timestamps and module name.
3. **Output locations** (from repo root):
   - `logs/main.log` — `INFO` and above
   - `logs/error.log` — `WARN` and above
4. **Console**: colored messages via `utilities.bettafits_utility_log_styler.ColorPrint` during bootstrap tasks.

---

## Database layer

```
DatabaseService (abstract)
    └── MySQLService
```

| Class | Role |
|-------|------|
| `DatabaseService` | Base class with `Connect()` stub |
| `MySQLService` | `mysql-connector-python` client; `Connect()`, `BasicInvoke(sql)`, reconnect/ping logic |

**Usage sketch** (from `api/`):

```python
from utilities.bettafits_utility_mysql import MySQLService

db = MySQLService(db_selected="bettafits")
rows = db.BasicInvoke("SELECT 1")
```

Or run the service module directly (path resolution is built in):

```bash
cd api
python3 services/database/bettafits_mysql_service.py
```

`UserService` is a placeholder for future user CRUD and is not connected to routes yet.

---

## API

| Method | Path | Response |
|--------|------|----------|
| `GET` | `/` | JSON status payload |

Additional routes and controllers are planned via `UserService` and related modules.

---

## Dependencies

Installed via `set-venv-mac.sh` from `dependencies/requirements.txt`:

| Package | Role |
|---------|------|
| Flask | HTTP server |
| mysql-connector-python | MySQL driver |
| python-dotenv | `.env` loading |
| Werkzeug, Jinja2, click, etc. | Flask stack |

To refresh the lockfile after changing packages in the venv:

```bash
./shellscripts/save-dependencies.sh
```

---

## Scripts

| Script | Purpose |
|--------|---------|
| `set-venv-mac.sh` | Create `venv/`, activate, `pip install -r dependencies/requirements.txt` |
| `shellscripts/save-dependencies.sh` | `pip freeze` → `dependencies/requirements.txt` |

Run `set-venv-mac.sh` with `source` so the venv stays active in your shell:

```bash
source ./set-venv-mac.sh
```

---

## Development notes

- **Coding conventions**: See [`ignore_contents/coding_conventions.md`](ignore_contents/coding_conventions.md) for file naming (`bettafits_*`, `bettafits_utility_*` under `api/utilities/`), CamelCase functions/classes, and snake_case variables.
- **Secrets**: Keep credentials in `api/app_secrets/.env`; never commit real passwords.
- **Config vs code**: Several `server.yml` fields (`port`, `allow_list`, `allow_method`) are defined but not yet applied in `bettafits_main.py` or middleware.
- **database.yml**: Empty; future work may centralize pool settings and schema name here.
- **MySQL defaults**: Replace inline fallbacks in `bettafits_mysql_service.py` with env-only values before production.

---

## Author

Elias Lopes — initial server scaffold (Flask entry, config, logging, MySQL service).
