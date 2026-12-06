# RemBot – Progress Tracker API

> 🚧 Work in progress

RemBot is a personal progress tracker for studies, side projects and online courses.
It is built as a REST API first; a Discord bot and a simple web app will use the same API later.

The idea: group your work into **goals** (e.g. a university subject, a project, a course),
split each goal into **tasks**, mark them as done and see your progress.

```
Category    Goal               Tasks
Studies  →  Math            →  Lab 1, Lab 2, Exam
Projects →  RemBot          →  Database, Endpoints, Discord bot
Courses  →  Kaggle: Pandas  →  Lesson 1, Lesson 2
```

## Tech stack

- **Python 3.13+**
- **FastAPI**: REST API with automatic interactive docs
- **SQLAlchemy 2.0**: ORM
- **Pydantic**: request and response validation
- **SQLite**: database

## Features

- [x] Relational data model: goals and tasks (one-to-many, foreign key, cascade delete)
- [x] Full CRUD for goals
- [x] Input validation with Pydantic (`422` for invalid data) and proper status codes (`201`, `404`)
- [x] CRUD for tasks and marking tasks as done (with completion timestamp)
- [ ] Progress statistics per goal
- [ ] Unit tests (pytest) and CI (GitHub Actions)
- [ ] Discord bot with reminders
- [ ] Web app
- [ ] Docker Compose setup
- [ ] Streaks and weekly summaries
- [ ] Natural language commands (LLM)

## API endpoints

### Goals

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/goals` | List all goals |
| `POST` | `/api/goals` | Create a goal |
| `GET` | `/api/goals/{goal_id}` | Get a single goal |
| `PATCH` | `/api/goals/{goal_id}` | Update a goal |
| `DELETE` | `/api/goals/{goal_id}` | Delete a goal and its tasks |

### Tasks

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/goals/{goal_id}/tasks` | List tasks of a goal |
| `POST` | `/api/goals/{goal_id}/tasks` | Add a task to a goal |
| `GET` | `/api/tasks/{task_id}` | Get a single task |
| `PATCH` | `/api/tasks/{task_id}` | Update a task or mark it as done |
| `DELETE` | `/api/tasks/{task_id}` | Delete a task |

### Other

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/health` | Health check |

## Getting started

```bash
git clone https://github.com/MikoV22/RemBot.git
cd RemBot

python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # Linux / macOS

pip install -r requirements.txt
fastapi dev
```

Then open **http://localhost:8000/docs** to explore and test the API in the browser.
The SQLite database file is created automatically on first run.

## Project structure

```
RemBot/
├── app/
│   ├── __init__.py    # marks app/ as a Python package
│   ├── main.py        # FastAPI app and endpoints
│   ├── database.py    # engine, session factory, get_db dependency
│   ├── models.py      # SQLAlchemy models (Goal, Task)
│   └── schemas.py     # Pydantic schemas
├── bot/               # Discord bot (planned)
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```
