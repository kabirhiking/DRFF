# Student Result Management System

A Django REST Framework (DRF) based API for managing student results, subjects, and grade calculations.

## Features

- **Student Management**: CRUD operations for students with name, roll number, and class
- **Subject Management**: Create and manage subjects
- **Result Management**: Record and track student marks for different subjects
- **Grade Calculation**: Automatic average marks and grade calculation
- **Student Details**: Get comprehensive student details including all results and grades
- **Roll-based Lookup**: Fetch student results by roll number

## Tech Stack

- Python 3.11.7
- Django 5.2.9
- Django REST Framework
- SQLite (default database)

## Models

### Student
- `name` - CharField (max 200 characters)
- `roll` - CharField (max 50 characters, unique)
- `class_name` - CharField (max 100 characters)

### Subject
- `name` - CharField (max 200 characters, unique)

### Result
- `student` - ForeignKey to Student
- `subject` - ForeignKey to Subject
- `marks` - PositiveIntegerField (0-100)
- **Constraint**: One result per student-subject combination

## Grade System

| Average Marks | Grade |
|--------------|-------|
| 80-100       | A+    |
| 70-79        | A     |
| 60-69        | A-    |
| 50-59        | B     |
| 40-49        | C     |
| 33-39        | D     |
| 0-32         | F     |

## Installation

1. **Clone the repository**
   ```bash
   cd E:\src\github\DRF\result_project
   ```

2. **Create and activate virtual environment**
   ```powershell
   # From result_project directory
   ..\venv\Scripts\Activate.ps1
   ```

3. **Install dependencies**
   ```bash
   pip install django djangorestframework
   ```

4. **Run migrations**
   ```bash
   python manage.py migrate
   ```

5. **Create superuser (optional)**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run development server**
   ```bash
   python manage.py runserver
   ```

## API Endpoints

### Students

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/students/` | List all students |
| POST | `/api/students/` | Create new student |
| GET | `/api/students/{id}/` | Get student details with results and grade |
| PUT | `/api/students/{id}/` | Update student |
| PATCH | `/api/students/{id}/` | Partial update student |
| DELETE | `/api/students/{id}/` | Delete student |
| GET | `/api/students/roll/{roll}/result/` | Get student by roll number |

### Subjects

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/subjects/` | List all subjects |
| POST | `/api/subjects/` | Create new subject |
| GET | `/api/subjects/{id}/` | Get subject details |

### Results

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/results/` | List all results |
| POST | `/api/results/` | Create new result |
| GET | `/api/results/{id}/` | Get result details |
| PUT | `/api/results/{id}/` | Update result |
| PATCH | `/api/results/{id}/` | Partial update result |
| DELETE | `/api/results/{id}/` | Delete result |

## API Examples

### Create Student
```bash
POST /api/students/
{
  "name": "John Doe",
  "roll": "2024001",
  "class_name": "Class 10"
}
```

### Create Subject
```bash
POST /api/subjects/
{
  "name": "Mathematics"
}
```

### Create Result
```bash
POST /api/results/
{
  "student": 1,
  "subject": 1,
  "marks": 85
}
```

### Get Student Details (with results and grade)
```bash
GET /api/students/1/

Response:
{
  "id": 1,
  "name": "John Doe",
  "roll": "2024001",
  "class_name": "Class 10",
  "results": [
    {
      "id": 1,
      "subject": {
        "id": 1,
        "name": "Mathematics"
      },
      "marks": 85
    }
  ],
  "average_marks": 85.0,
  "grade": "A+"
}
```

### Get Student by Roll Number
```bash
GET /api/students/roll/2024001/result/
```

## Project Structure

```
result_project/
├── manage.py
├── db.sqlite3
├── README.md
├── core/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py          # Student, Subject, Result models
│   ├── serializers.py     # DRF serializers
│   ├── views.py           # API viewsets
│   ├── urls.py            # API routes
│   ├── tests.py
│   └── migrations/
└── result_project/
    ├── __init__.py
    ├── settings.py
    ├── urls.py
    ├── asgi.py
    └── wsgi.py
```

## Development

### Running Migrations
```bash
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate
```

### Accessing Admin Panel
```bash
# Create superuser
python manage.py createsuperuser

# Access at: http://127.0.0.1:8000/admin/
```

## Notes

- The `unique_together` constraint on Result model ensures one result per student-subject pair
- Student detail endpoint automatically calculates average marks and grade
- Roll numbers must be unique across all students
- Subject names must be unique

## License

This project is for educational purposes.
