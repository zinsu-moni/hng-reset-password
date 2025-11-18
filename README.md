# FastAPI Password Reset (No OTP)

This project implements a password-reset flow using FastAPI, PostgreSQL (async SQLAlchemy), Passlib (bcrypt), and SendGrid for email.

Features
- Request password reset (generates a secure token and emails a reset link)
- Reset password using token

Quickstart
1. Create a `.env` file with the following keys:

```
DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/dbname
SENDGRID_API_KEY=your_sendgrid_api_key
SENDGRID_FROM_EMAIL=noreply@example.com
FRONTEND_URL=https://myfrontend.com
```

2. Install dependencies (recommended into a venv):

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

3. Run the app:

```powershell
uvicorn main:app --reload
```

Notes
- The email sending function is synchronous — in production run it in a background task or threadpool.
- Consider using Alembic for migrations (alembic is included in requirements).
