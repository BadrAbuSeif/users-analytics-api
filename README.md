# Users Analytics API

A users CRUD API with analytics endpoints, built with **FastAPI**, **MySQL**, **MongoDB**, **NumPy** and **Docker**. User data is stored in MySQL, and MongoDB is used for activity logs.

## Endpoints

| Method | Path | Description |
|---|---|---|
| POST | `/users/` | Create a user |
| GET | `/users/` | List users |
| GET | `/users/{user_id}` | Get one user |
| PUT | `/users/{user_id}` | Update a user |
| DELETE | `/users/{user_id}` | Delete a user |
| GET | `/analytics/operations` | Operation counts |
| GET | `/analytics/activity-by-hour` | Activity by hour |
| GET | `/analytics/users` | User statistics |
| GET | `/analytics/age-distribution` | Age distribution |

## Run with Docker

```bash
docker compose up --build
```

Open Swagger UI: http://localhost:8006/docs

The passwords in `docker-compose.yml` are for local development only.
