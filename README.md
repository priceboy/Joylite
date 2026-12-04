# Joylite Health Group

Public website: https://joylite.vercel.app

## Django admin backend

The `backend/` directory contains the Django application used to manage the medical product catalogue:

- Django admin at `/admin/`
- Product create, edit and delete
- XAF pricing and stock status
- Product image uploads to Supabase Storage
- Public JSON catalogue at `/api/products/`
- Health check at `/api/health/`

## Infrastructure

- Vercel hosts the public website.
- Render hosts the Django API and admin application.
- Supabase provides PostgreSQL and public product-image storage.

### Supabase setup

1. Create a Supabase project.
2. In **Project Settings → Database**, copy the **Session pooler** connection string (not the direct connection string if your Render host does not support IPv6). Use the URI format and replace its password placeholder with the database password.
3. In **Storage**, create a bucket named `joylite-media` and make it public so product images can be displayed on the public catalogue.
4. In **Storage → Configuration → S3**, enable the S3 protocol. Copy the exact S3 endpoint and region shown there.
5. In **Storage → S3 Access Keys**, create an access key and secret for the project. Copy the secret immediately; Supabase only shows it when created.

### Render deployment

1. In Render, choose **New → Blueprint** and connect this repository. Render reads `render.yaml`.
2. Set the following secrets in the `joylite-api` service environment:
   - `DATABASE_URL`: Supabase Session pooler URI, including the database password.
   - `SUPABASE_URL`: project URL, e.g. `https://YOUR_PROJECT_REF.supabase.co`.
   - `SUPABASE_S3_ACCESS_KEY_ID` and `SUPABASE_S3_SECRET_ACCESS_KEY`: values from Supabase Storage S3 Access Keys.
   - `SUPABASE_S3_REGION`: exact region shown in the Supabase S3 configuration.
   - `SUPABASE_S3_ENDPOINT`: exact S3 endpoint copied from the Supabase S3 configuration (typically `https://YOUR_PROJECT_REF.storage.supabase.co/storage/v1/s3`).
   - `JOY_ADMIN_PASSWORD`: the initial password for the `Larissa` superuser. Keep this secret out of GitHub.
3. Deploy. Render runs migrations and bootstraps the admin on startup.
4. Check `https://joylite-api.onrender.com/api/health/`, then sign in at `https://joylite-api.onrender.com/admin/`.

The Supabase bucket must be public for the public product catalogue. Do not put the Supabase service-role key in the browser or GitHub. Use the S3 credentials only as Render environment secrets.

### Local development

```bash
cd backend
python -m venv .venv
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
