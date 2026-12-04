# Joylite Health Group

Public website: https://joylite.vercel.app

## Django admin backend

The `backend/` directory contains the Django application used to manage the medical product catalogue. It provides:

- Django admin at `/admin/`
- Product create, edit and delete
- XAF pricing and stock status
- Product image uploads (configure Cloudinary for persistent image storage)
- Public JSON catalogue at `/api/products/`
- Health check at `/api/health/`

### Deploy the backend

1. Create a Render account and connect this GitHub repository.
2. Create a new Blueprint deployment from the repository; Render reads `render.yaml`.
3. Set the secret `JOY_ADMIN_PASSWORD` in Render. Do not commit it to GitHub.
4. For persistent product image uploads, set `CLOUDINARY_URL` from your Cloudinary dashboard.
5. Once deployed, open `https://joylite-api.onrender.com/admin/` and sign in as `Larissa`.

The initial admin is bootstrapped at service start from environment variables. To reset the password later, set `JOY_ADMIN_RESET_PASSWORD=true` for one deploy, then remove that flag.

### Local development

```bash
cd backend
python -m venv .venv
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Never store admin passwords, database credentials, or Cloudinary credentials in source control.
