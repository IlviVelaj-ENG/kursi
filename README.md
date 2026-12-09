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

Run the certificate setup once from the repository root. On macOS, approve the
Keychain prompt to trust the local CA for SSL.

```sh
sh scripts/setup-local-tls.sh
security add-trusted-cert -r trustRoot -p ssl tls/localhost-ca.crt
docker compose up --build
```

- Frontend: `https://localhost:3443` (Nginx proxies `/api/` to Django)
- HTTP redirect: `http://localhost:3000`
- Direct development backend: `http://127.0.0.1:8000`

Docker Compose starts PostgreSQL and runs Django migrations on startup.
The `postgres_data` volume keeps database data across container restarts and
rebuilds. PostgreSQL is reachable by Django on the Compose network.

The Compose defaults are for local development. To choose different database
credentials before first startup, set `POSTGRES_DB`, `POSTGRES_USER`, and
`POSTGRES_PASSWORD` in a root-level `.env` file. Django uses SQLite when run
without `POSTGRES_HOST`, as in the standalone setup above.

### Smoke tests

After generating the local TLS certificates, run the one-off test container:

```sh
docker compose run --rm --build smoke-test
```

It checks the HTTP redirect, verifies the HTTPS certificate, loads the React
page, checks both API responses through Nginx, and verifies that Django can
connect to PostgreSQL and has applied its migrations.

On pull requests, GitHub Actions builds and tests the proposed merge commit.
After the smoke tests pass, Trivy reports OS and package vulnerabilities in the
same image. Review the **Scan the tested image with Trivy** step for installed
and fixed versions when preparing a patch. Findings are reported in the run
logs. Pushes to the default branch rebuild and rescan the merged code before
publishing the image.
