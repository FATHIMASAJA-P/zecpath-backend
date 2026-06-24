# Zecpath Backend

AI-Powered Job Portal & Automated Hiring Assistant

## Tech Stack
- Python 3.10
- Django 5.2
- Django REST Framework
- SQLite (Development)

## Setup Instructions

1. Clone the repository
   git clone https://github.com/FATHIMASAJA-P/zecpath-backend.git

2. Create virtual environment
   python -m venv venv
   venv\Scripts\activate

3. Install dependencies
   pip install -r requirements.txt

4. Run migrations
   python manage.py migrate

5. Create superuser
   python manage.py createsuperuser

6. Run server
   python manage.py runserver

## Project Structure
- core/ — Main app (User, Employer, Candidate, Job, Application)
- zecpath_backend/ — Project settings and URL configuration

## API Endpoints
- GET  /jobs/         — List all jobs
- POST /jobs/create/  — Create a new job
- GET  /users/        — List all users