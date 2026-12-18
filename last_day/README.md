# Copper & Crumb Cafe Management

A Django cafe-management prototype with a Veg/Non-Veg menu, reservations for numbered tables, expense tracking, itemized bills, payment status, Django admin, and a REST API.

## Run locally

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/`. Local development uses SQLite by default. Create an admin login with `python manage.py createsuperuser`; the admin is at `/admin/`.

## Deploy to Vercel

1. Push this folder to a Git repository and import it into Vercel. Set the project **Root Directory** to this folder.
2. Create a persistent managed **MySQL** database outside the Vercel function filesystem.
3. Add these Vercel environment variables for Preview and Production:
   - `SECRET_KEY`: a long, unique secret value.
   - `DEBUG`: `False`.
   - `DATABASE_URL`: the MySQL connection URL supplied by your database provider (usually `mysql://USER:PASSWORD@HOST:PORT/DATABASE`).
4. Deploy the project with Vercel's Django preset. Vercel detects `manage.py` and the WSGI entry point, then collects static files from the configured `STATIC_ROOT`.
5. Apply migrations to the same MySQL database before using the app:

   ```powershell
   $env:DATABASE_URL = "mysql://USER:PASSWORD@HOST:PORT/DATABASE"
   python manage.py migrate
   ```

   Use the provider's required SSL/query options if its connection URL includes them. Do not commit the real database URL or `SECRET_KEY`.

The UI starts at `/`; the browsable API is at `/api/`. Vercel's writable function filesystem is temporary, so the deployed application requires `DATABASE_URL` and will fail clearly if it is missing rather than silently using an ephemeral SQLite database.
