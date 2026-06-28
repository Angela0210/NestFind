# NestFind 🏠

A property listing web application built with Django. Browse real estate listings by type and status, view detailed property information, and manage listings through the Django admin panel.

---

## Features

- Browse all property listings on the homepage
- View detailed info for each property (location, price, area, rooms, floor, year built)
- Filter properties by type (Apartment, House, Studio, Villa, Office, Land, Commercial)
- Property status tracking (For Sale, For Rent, Sold, Rented)
- Agency profiles linked to each listing
- Image upload support for property photos
- Django Admin panel for full CRUD management

---

## Tech Stack

- **Backend:** Python 3.12, Django
- **Database:** SQLite3
- **Frontend:** HTML templates (Django templating engine)
- **Media:** Pillow (image handling)

---

## Project Structure

```
nestfind/
├── manage.py
├── db.sqlite3
├── media/                        # Uploaded property images
├── nestfind/                     # Project config
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── properties/                   # Main app
    ├── models.py                 # Agency & Property models
    ├── views.py                  # index & details views
    ├── urls.py
    ├── admin.py
    ├── migrations/
    └── templates/
        └── properties/
            ├── base.html
            ├── index.html
            └── details.html
```

---

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/nestfind.git
cd nestfind
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install django pillow
```

### 4. Run migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create a superuser (for admin access)

```bash
python manage.py createsuperuser
```

### 6. Start the development server

```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000` to view the app.  
Visit `http://127.0.0.1:8000/admin` to manage listings.

---

## Models

### Agency
| Field | Type |
|---|---|
| name | CharField |
| country | CharField |
| city | CharField |
| year_founded | PositiveIntegerField |
| website | URLField |

### Property
| Field | Type |
|---|---|
| agency | ForeignKey (Agency) |
| title | CharField |
| image | ImageField |
| location | CharField |
| city | CharField |
| area | DecimalField (m²) |
| rooms | PositiveIntegerField |
| floor | PositiveIntegerField |
| year_built | PositiveIntegerField |
| property_type | CharField (choices) |
| status | CharField (choices) |
| price | DecimalField |

---

## Notes

- `DEBUG = True` — for development only. Set to `False` in production.
- The `SECRET_KEY` in `settings.py` should be replaced with an environment variable before deploying.
- `db.sqlite3` and `media/` are excluded from version control via `.gitignore`.
