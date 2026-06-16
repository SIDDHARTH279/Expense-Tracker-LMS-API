# Course Marketplace LMS API

A comprehensive Learning Management System (LMS) and Course Marketplace API built with Django and Django REST Framework. Multi-role platform for Students, Instructors, and Admins to create, enroll, and manage online courses.

## Features

- ✅ Multi-role authentication (Student, Instructor, Admin)
- ✅ Course creation and management by instructors
- ✅ Student enrollment in courses
- ✅ Review and rating system
- ✅ Lesson management with video content
- ✅ Payment tracking and transaction management
- ✅ Advanced filtering, search, and ordering
- ✅ Pagination for large datasets
- ✅ Custom actions (enroll, add_review)
- ✅ Comprehensive test coverage

## Tech Stack

- **Backend**: Django 4.x, Django REST Framework 3.x
- **Database**: SQLite
- **Authentication**: Django built-in User model with custom Profile
- **Testing**: Django TestCase, DRF APITestCase
- **Filtering**: django-filter
- **Python**: 3.8+

## Installation

```bash
# Clone the repository
git clone https://github.com/SIDDHARTH279/lms-api-django-drf.git
cd lms-api-django-drf

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

# Install dependencies
pip install django djangorestframework django-filter

# Run migrations
python manage.py migrate

# Create superuser for admin access
python manage.py createsuperuser

# Run tests
python manage.py test courses

# Start development server
python manage.py runserver
```

## API Endpoints

### Profiles
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/profiles/` | List all profiles |
| POST | `/api/profiles/` | Create profile |
| GET | `/api/profiles/{id}/` | Get specific profile |
| PUT | `/api/profiles/{id}/` | Update profile |
| DELETE | `/api/profiles/{id}/` | Delete profile |

### Courses
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/courses/` | List all courses |
| POST | `/api/courses/` | Create course (instructor only) |
| GET | `/api/courses/{id}/` | Get course details |
| PUT | `/api/courses/{id}/` | Update course |
| DELETE | `/api/courses/{id}/` | Delete course |
| POST | `/api/courses/{id}/enroll/` | Enroll in course |
| POST | `/api/courses/{id}/add_review/` | Add course review |

### Lessons
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/lessons/` | List all lessons |
| POST | `/api/lessons/` | Create lesson |
| GET | `/api/lessons/{id}/` | Get lesson details |
| PUT | `/api/lessons/{id}/` | Update lesson |
| DELETE | `/api/lessons/{id}/` | Delete lesson |

### Enrollments
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/enrollments/` | List enrollments |
| POST | `/api/enrollments/` | Create enrollment |
| GET | `/api/enrollments/{id}/` | Get enrollment |
| PUT | `/api/enrollments/{id}/` | Update progress |
| DELETE | `/api/enrollments/{id}/` | Remove enrollment |

### Reviews
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/reviews/` | List all reviews |
| POST | `/api/reviews/` | Create review |
| GET | `/api/reviews/{id}/` | Get review |
| PUT | `/api/reviews/{id}/` | Update review |
| DELETE | `/api/reviews/{id}/` | Delete review |

### Payments
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/payments/` | List payments |
| POST | `/api/payments/` | Create payment |
| GET | `/api/payments/{id}/` | Get payment details |
| PUT | `/api/payments/{id}/` | Update payment |
| DELETE | `/api/payments/{id}/` | Delete payment |

## Example Usage

### 1. Create a Course (as Instructor)
```bash
curl -X POST http://localhost:8000/api/courses/ \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Python Basics",
    "description": "Learn Python from scratch",
    "price": "99.99",
    "category": "programming",
    "level": "beginner"
  }'
```

### 2. Enroll in Course (as Student)
```bash
curl -X POST http://localhost:8000/api/courses/1/enroll/ \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json"
```

### 3. Add Review to Course
```bash
curl -X POST http://localhost:8000/api/courses/1/add_review/ \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "rating": 5,
    "comment": "Excellent course!"
  }'
```

### 4. Filter Courses by Category
```bash
curl http://localhost:8000/api/courses/?category=programming
```

### 5. Search Courses
```bash
curl http://localhost:8000/api/courses/?search=python
```

### 6. Order Courses by Price
```bash
curl http://localhost:8000/api/courses/?ordering=price
```

## Role-Based Access

### Student
- ✅ View courses
- ✅ Enroll in courses
- ✅ Leave reviews
- ✅ Track progress
- ❌ Create courses
- ❌ Manage other enrollments

### Instructor
- ✅ Create and manage own courses
- ✅ Upload lessons
- ✅ View student enrollments
- ✅ See course reviews
- ❌ Edit other instructor's courses
- ❌ Delete payments

### Admin
- ✅ Full access to all resources
- ✅ Manage users and roles
- ✅ Monitor payments
- ✅ View analytics

## Testing

Run all tests:
```bash
python manage.py test courses
```

Run with verbose output:
```bash
python manage.py test courses --verbosity=2
```

Run specific test class:
```bash
python manage.py test courses.tests.CourseAPITest
```

## Project Structure