# DjangoCourseManagement

A RESTful API built with Django, Django REST Framework, and Pandas that allows administrators to manage courses, teachers, and students efficiently. The system supports creating and organizing courses, assigning teachers, enrolling students, and importing data from CSV/Excel files with validation. It also includes filtering and searching capabilities across all resources.

---

## Features

- Manage courses, teachers, and students
- Create and organize courses, assign teachers, and enroll students
- Import data from CSV/Excel files with validation
- Filter and search across all resources
- Full CRUD operations for all resources
- RESTful API endpoints

---

## Tech Stack

- **Backend:** Django, Django REST Framework
- **Data Processing:** Pandas
- **Database:** SQLite (default) / PostgreSQL
- **Language:** Python 3.x

---

## Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/DjangoCourseManagement.git
cd DjangoCourseManagement
```

2. **Create a virtual environment**
```bash
python -m venv env
source env/bin/activate  # On Windows: env\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Apply migrations**
```bash
python manage.py migrate
```

5. **Run the server**
```bash
python manage.py runserver
```