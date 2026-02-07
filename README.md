# Shyam Sarkar Tours & Travels

Dynamic travel SaaS foundation with:

- Django + DRF backend (`APIView` only, single app `masterapp`).
- Flutter (Web/Mobile) frontend using GetX and MVC module structure.
- CMS-first data model where menu, page, section, banners, destination, package, and policies are admin-controlled.

## Backend quick start

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install django djangorestframework djangorestframework-simplejwt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver 0.0.0.0:8000
```

## Flutter quick start

```bash
flutter pub get
flutter run -d chrome
```
