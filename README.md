
Anime Battle Manager — minimal Django skeleton.

How to run:

1. Create a virtualenv and install dependencies:
   python -m venv venv
   source venv/bin/activate  # or venv\Scripts\activate on Windows
   pip install django pillow

2. Apply migrations and create superuser:
   python manage.py makemigrations
   python manage.py migrate
   python manage.py createsuperuser

3. Run development server:
   python manage.py runserver

Admin: http://127.0.0.1:8000/admin/
