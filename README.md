# Due Diligence Mobile App

A mobile-friendly Flask application for managing locations with expandable sections (Computers, Printers, etc.).

## Features
- Mobile-responsive design with Bootstrap 5
- Add/Edit/Delete entries with photos
- Camera integration for photo capture
- Expandable/collapsible sections
- Home page for managing multiple locations
- SQLite database with SQLAlchemy ORM

## Setup
1. Install requirements: `pip install -r requirements.txt`
2. Run the app: `python run.py`
3. Access at: `http://localhost:5000` or `http://YOUR_IP:5000` for mobile access

## Structure
- `app/` - Main application package
- `app/models.py` - Database models
- `app/views.py` - Routes and API endpoints
- `app/templates/` - HTML templates
- `run.py` - Application entry point