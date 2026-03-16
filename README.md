# Painting & Surface Finishing Marketplace

Quickstart guide for running the full stack locally.

## Stack
- Backend: Django + DRF + JWT (`backend/`)
- Frontend: React + Redux + PayPal (`frontend/`)
- AI Chat: OpenRouter via OpenAI-compatible SDK

## Prerequisites
- Python 3.12+
- Node.js 18+
- npm
- Windows PowerShell (commands below are PowerShell-friendly)

## 1. Backend Setup

From workspace root:

```powershell
.\venv\Scripts\python -m pip install -r .\backend\requirements.txt
```

If `requirements.txt` is not present, install directly:

```powershell
.\venv\Scripts\python -m pip install djangorestframework djangorestframework-simplejwt django-cors-headers Pillow openai
```

Create `backend/.env`:

```env
OPENROUTER_API_KEY=your_openrouter_key
OPENROUTER_MODEL=openai/gpt-4o-mini
OPENROUTER_BASE_URL=https://openrouter.ai/api/v1
OPENROUTER_SITE_URL=http://localhost:3000
OPENROUTER_APP_NAME=Painting & Surface Finishing Marketplace
```

Run migrations:

```powershell
Set-Location .\backend
..\venv\Scripts\python manage.py migrate
```

Optional admin user:

```powershell
..\venv\Scripts\python manage.py createsuperuser
```

Start backend:

```powershell
..\venv\Scripts\python manage.py runserver
```

Backend base URL: `http://localhost:8000`

## 2. Frontend Setup

In a new terminal:

```powershell
Set-Location .\frontend
npm install
```

Create `frontend/.env`:

```env
REACT_APP_PAYPAL_CLIENT_ID=your_paypal_sandbox_client_id
```

Start frontend:

```powershell
npm start
```

Frontend URL: `http://localhost:3000`

## 3. Seed Data

A data migration seeds sample services automatically (`services.0003_seed_services`).

To verify seeded services:

```powershell
Set-Location ..\backend
..\venv\Scripts\python manage.py shell -c "from services.models import Service; print(Service.objects.count()); print(list(Service.objects.values_list('service_name', flat=True)))"
```

## 4. Login and Basic Flow
- Register a user at `/register`
- Sign in at `/signin`
- Browse services at `/`
- View details at `/services/:id`
- Use chat (auth required) through `/api/v1/chat/ask/`

## 5. Notes
- Chat endpoint returns `400` if `OPENROUTER_API_KEY` is missing.
- PayPal seller payout routing (`payee.merchant_id`) is only applied when merchant ID format is valid.
- Invalid merchant IDs are cleaned by migration `users.0002_clear_invalid_merchant_ids`.

## 6. Useful Commands

Backend checks:

```powershell
Set-Location .\backend
..\venv\Scripts\python manage.py check
```

Frontend production build:

```powershell
Set-Location .\frontend
npm run build
```
