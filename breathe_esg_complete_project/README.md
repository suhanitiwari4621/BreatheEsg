# Breathe ESG — ESG Ingestion & Audit Review Platform

## Overview

Prototype ESG platform built with Django REST + React.

Supports:
- SAP CSV ingestion
- Utility electricity ingestion
- Travel activity ingestion
- emissions normalization
- suspicious record detection
- analyst review workflow
- audit locking

## Stack

Backend:
- Django
- Django REST Framework
- PostgreSQL

Frontend:
- React
- Vite
- Tailwind CSS

Deployment:
- Railway
- Vercel

## Running Backend

```bash
cd backend
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Running Frontend

```bash
cd frontend
npm install
npm run dev
```

## Deployment

Backend → Railway
Frontend → Vercel