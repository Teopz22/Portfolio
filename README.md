# John Ryan V. Teope — Portfolio

A personal portfolio website built with Django.

## Live Site
https://johnryanteope.pythonanywhere.com

## Features
- Dynamic content managed via Django Admin
- Responsive design (mobile & desktop)
- Sections: About, Skills, Education, Projects, Contact

## Tech Stack
- Python / Django
- SQLite
- HTML, CSS, JavaScript
- Hosted on PythonAnywhere

## Setup Instructions

### 1. Clone the repository
git clone https://github.com/jjteopz/your-repo.git
cd your-repo

### 2. Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux

### 3. Install dependencies
pip install -r requirements.txt

### 4. Run migrations
python manage.py migrate

### 5. Create superuser
python manage.py createsuperuser

### 6. Run the server
python manage.py runserver

### 7. Add your data
Go to http://127.0.0.1:8000/admin and add your info.