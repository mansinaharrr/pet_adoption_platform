# Pet Adoption & Rescue Platform

A complete full-stack Pet Adoption & Rescue Platform built using FastAPI and Jinja2 templates with Bootstrap 5. 
This application provides a modern, responsive, SaaS-quality experience for adopting pets, managing rescue centers, volunteering, and more.

## Features

- **Authentication**: JWT-based login and registration (User/Admin roles).
- **Pet Management**: Full CRUD operations for Pets and Rescue Centers.
- **Search & Filtering**: Filter available pets by species, breed, gender, age, size, and behavioral traits.
- **Adoption Flow**: Submit and manage adoption requests.
- **User Dashboard**: Users can track their adoption requests and volunteer applications.
- **Admin Dashboard**: Full admin panel to manage users, centers, pets, and review applications.
- **Get Involved**: Dedicated pages for Volunteering, Donating, and Events.
- **Responsive Design**: Built with Bootstrap 5 for a mobile-friendly, clean UI.

## Folder Structure

```text
pet_adoption_platform/
├── alembic/                # Database migrations (Alembic)
├── app/                    # Application source code
│   ├── controllers/        # Route handlers and business logic
│   ├── static/             # Static files (CSS, JS, Images)
│   ├── templates/          # Jinja2 HTML templates
│   ├── uploads/            # Uploaded files (Pets & Centers images)
│   ├── utils/              # Helper utilities (security, deps)
│   ├── database.py         # DB connection & SQLAlchemy setup
│   ├── main.py             # FastAPI application instance & routing
│   ├── models.py           # SQLAlchemy ORM models
│   └── schemas.py          # Pydantic validation schemas
├── .env.example            # Environment variables template
├── alembic.ini             # Alembic configuration
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation
```

## Screenshots

*(Placeholders for screenshots)*

- **Landing Page**: `![Landing Page](placeholder_landing.png)`
- **Available Pets**: `![Available Pets](placeholder_pets.png)`
- **Pet Details**: `![Pet Details](placeholder_details.png)`
- **Admin Dashboard**: `![Admin Dashboard](placeholder_admin.png)`

## Installation & Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd pet_adoption_platform
   ```

2. **Create a virtual environment and activate it**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Variables**
   Copy the example `.env` file and adjust settings as needed:
   ```bash
   cp .env.example .env
   ```

5. **Database Migration**
   Apply Alembic migrations to set up the SQLite database:
   ```bash
   alembic upgrade head
   ```

6. **Run Locally**
   Start the FastAPI development server:
   ```bash
   uvicorn app.main:app --reload
   ```
   The platform will be available at `http://127.0.0.1:8000`.

## Deploy to Render

This application is ready to be deployed on Render without Docker.

1. Connect your GitHub repository to Render as a **Web Service**.
2. **Build Command**: `pip install -r requirements.txt && alembic upgrade head`
3. **Start Command**: `uvicorn app.main:app --host 0.0.0.1 --port 10000`
4. **Environment Variables**:
   - `DATABASE_URL`: Add your PostgreSQL connection string provided by Render PostgreSQL database. (The app will automatically detect non-sqlite URL).
   - `SECRET_KEY`: Set a secure random string.
   - `ALGORITHM`: `HS256`
   - `ACCESS_TOKEN_EXPIRE_MINUTES`: `30`

Ensure you commit your `.env.example` but keep `.env` in `.gitignore`.
