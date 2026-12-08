# Kursi — Django + React Random API

A minimal full-stack project with a Django backend API and a React (Vite) frontend.

## Endpoints

- `GET /api/random-number/` — returns `{"number": <1..100>}`
- `GET /api/random-message/` — returns `{"message": "<random string>"}`

## Running Locally

### 1. Backend (Django)

```powershell
cd backend
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py runserver
```

Runs on `http://127.0.0.1:8000`.

### 2. Frontend (React + Vite)

```powershell
cd frontend
npm.cmd run dev
```

Runs on `http://localhost:5173` and proxies `/api` requests to Django.

### 3. Running with Docker Compose

```powershell
docker compose up --build
```

- Frontend: `http://localhost:3000` (served via Nginx, proxies `/api/` to the backend)
- Backend: `http://localhost:8000`
