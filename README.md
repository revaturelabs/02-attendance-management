# Attendance Management

A full-stack attendance management application built with FastAPI (backend) and React + TypeScript + MUI (frontend).

## Prerequisites

- Python 3.12+
- Node.js 18+
- MongoDB running on `localhost:27017`

---

## Backend Application

- **API URL:** http://localhost:8002
- **Port:** 8002

### Install Dependencies

```bash
cd backend
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Seed Data

```bash
cd backend
source .venv/bin/activate
python seed.py
```

### Start the API Server

```bash
cd backend
source .venv/bin/activate
uvicorn app.main:app --host 0.0.0.0 --port 8002
```

### Run Tests

```bash
cd backend
source .venv/bin/activate
python -m pytest tests/ -v
```

---

## Frontend Application

- **Application URL:** http://localhost:5172
- **Port:** 5172

### Login Credentials

| Role       | Email             | Password      |
|------------|-------------------|---------------|
| Admin      | admin@test.com    | Admin@123     |
| HR Manager | hr@test.com       | Manager@123   |
| Employee   | employee@test.com | Employee@123  |

### Install Dependencies

```bash
cd frontend
npm install
```

### Start the Frontend Application

```bash
cd frontend
npm run dev
```
