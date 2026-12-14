# Users Analytics API

![tests](https://github.com/BadrAbuSeif/users-analytics-api/actions/workflows/tests.yml/badge.svg)

A REST API for managing users and posts, with analytics on top of the activity logs.
Built with **FastAPI**, **MongoDB**, **Pandas**, **NumPy** and **Docker**.

## Features

- Users CRUD with email validation and unique emails
- Posts CRUD with image upload (JPG, PNG, WEBP, GIF, up to 5 MB)
- Every user create, update and delete is logged
- Analytics: operation counts, activity by hour, age statistics

## Quick start

```bash
git clone https://github.com/BadrAbuSeif/users-analytics-api.git
cd users-analytics-api
docker compose up --build
```

Then open the interactive docs at <http://localhost:8001/docs>.

## Endpoints

| Method | Path | Description |
|---|---|---|
| POST, GET | `/users/` | Create a user / list users |
| GET, PUT, DELETE | `/users/{user_id}` | Read, update or delete a user |
| POST, GET | `/posts/` | Create a post (form data) / list posts |
| GET, PUT, DELETE | `/posts/{post_id}` | Read, update or delete a post |
| GET | `/analytics/operations` | Count of each operation |
| GET | `/analytics/activity-by-hour` | Operations per hour (UTC) |
| GET | `/analytics/users` | Total users, average, min and max age |
| GET | `/analytics/age-distribution` | Mean, median, std and percentiles |

## Project structure

```
app/
  main.py              # app setup and startup checks
  mongo.py             # database connection
  schemas.py           # request and response models
  routes.py            # user endpoints
  posts_routes.py      # post endpoints
  analytics_routes.py  # analytics endpoints
  crud.py              # user database operations
  crud_posts.py        # post database operations
  analytics.py         # Pandas / NumPy calculations
  storage.py           # image files
  utils.py             # shared helpers
tests/                 # API tests
```

## Configuration

| Variable | Default |
|---|---|
| `MONGO_URL` | `mongodb://mongo:27017` |
| `MONGO_DATABASE` | `app_logs` |

## Tests

The tests use an in-memory database, so MongoDB does not need to be running.

```bash
pip install -r requirements-dev.txt
pytest
```
