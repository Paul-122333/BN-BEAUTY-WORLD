# BN Beauty World

A complete starter Django website for BN Beauty World, Nakifuma, Mukono District, opposite Kiyembe, Uganda.

## Features
- Luxury black-and-gold responsive design
- Admin-managed homepage carousel
- Men's haircuts, women's hairstyles, bridal services and nail designs
- Admin-managed service images, descriptions and UGX prices
- Appointment request form and appointment management in Django Admin
- SQLite database for local development
- Uploaded images stored in `media/`

## Setup (Windows PowerShell)

1. Extract the ZIP.
2. Open the extracted `BN_Beauty_World` folder in VS Code.
3. Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

4. Install requirements:

   ```powershell
   python -m pip install -r requirements.txt
   ```

5. Create database tables:

   ```powershell
   python manage.py makemigrations salon
   python manage.py migrate
   ```

6. Create your administrator account:

   ```powershell
   python manage.py createsuperuser
   ```

7. Start the development server:

   ```powershell
   python manage.py runserver
   ```

8. Visit:
   - Website: http://127.0.0.1:8000/
   - Admin: http://127.0.0.1:8000/django-admin/

## Add content
Log in to Django Admin. Add carousel slides and service styles. Upload images using the image fields. Mark slides/services active to display them publicly.

## Important
This is a local-development starter. Before publishing publicly, configure production hosting, HTTPS, `DEBUG=False`, a secure secret key, allowed hosts, backups, and production media storage. Appointment submissions are requests; confirm bookings with customers.
BY Paunz pro NSIBIRWA PAUL.
