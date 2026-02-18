# 📚 Mini LMS

> A minimalist Learning Management System built with Django & vanilla JS, styled like an Excalidraw sketch.

---

## ✨ What is this?

Mini LMS is a lightweight educational platform where **instructors create courses** and **students submit assignments**. Think of it as a stripped-down version of Canvas or Moodle, but way simpler and actually kind of fun to look at.

Built as a learning project to understand Django REST Framework, JWT authentication, and role-based permissions.

---

## 🎨 Design Philosophy

The entire UI follows the **Excalidraw aesthetic**:
- White backgrounds
- Hand-drawn black borders
- Playful Caveat font
- Hard shadows instead of soft blur
- Minimal, sketch-like interface

No gradients. No glassmorphism. No AI slop. Just clean, functional design that feels like someone drew it on a whiteboard.

---

## 🚀 Features

### Authentication
- ✅ User registration with role selection (Student / Instructor)
- ✅ JWT-based login (access + refresh tokens)
- ✅ Protected routes (no peeking without login)

### Courses
- ✅ Instructors create courses with title + description
- ✅ Students browse all available courses
- ✅ Auto-assignment of instructor on course creation

### Assignments
- ✅ Instructors create assignments with due dates
- ✅ Students submit text-based answers
- ✅ Auto-assignment of student on submission

### UI/UX
- ✅ Responsive design (desktop + mobile friendly)
- ✅ Toast notifications for user feedback
- ✅ Smooth animations and micro-interactions
- ✅ No page reloads — everything is async
---

## 📸 Screenshots

### Login Page
Clean, minimal, hand-drawn aesthetic with JWT authentication.
![Login Page](screenshots/login.png)

### Courses Page
Browse all courses + quick creation form at the top.
![Courses Page](screenshots/course.png)

### Assignments Page
Two-column layout: assignment list on the left, submission form on the right.
![Assignments Page](screenshots/assigment.png)
---

## 🛠 Tech Stack

**Backend:**
- Python 3.12
- Django 6.0
- Django REST Framework
- SimpleJWT (authentication)
- SQLite (database)
- django-cors-headers (API access)

**Frontend:**
- Vanilla HTML/CSS/JS (no frameworks)
- Fetch API for async requests
- LocalStorage for token management
- Google Fonts (Caveat)

---

## 📦 Installation

### 1. Clone & Setup
```bash
git clone <your-repo-url>
cd mini_lms
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### 2. Install Dependencies
```bash
pip install django djangorestframework djangorestframework-simplejwt django-cors-headers
pip freeze > requirements.txt
```

### 3. Database Setup
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Run the Server
```bash
python manage.py runserver
```

Server runs at: `http://127.0.0.1:8000`

---

## 🎯 Usage

### Step 1: Open the Frontend
Navigate to the `frontend/` folder and open `index.html` in your browser.

### Step 2: Register an Account
- Click "Register here"
- Choose a username, email, password
- Select your role: **Student** or **Instructor**

### Step 3: Login
- Use your credentials to login
- You'll get redirected to the Courses page

### Step 4: Create a Course (Instructors only)
- Fill in the "Create a new course" form
- Click "Create Course"
- Your course appears in the list below

### Step 5: Create an Assignment (Instructors only)
Use the API directly via the `.http` file or Postman:
```http
POST http://127.0.0.1:8000/api/courses/assignments/
Authorization: Bearer <your-token>

{
  "course": 1,
  "title": "Assignment 1",
  "description": "Complete this task",
  "due_date": "2026-03-01"
}
```

### Step 6: Submit an Assignment (Students)
- Navigate to the Assignments page
- Click an assignment on the left to select it
- Write your answer in the text box
- Click "Submit"

---

## 📂 Project Structure

```
mini_lms/backend/
│
├── manage.py
├── requirements.txt
├── db.sqlite3
│
├── config/              # Main Django settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── accounts/            # Authentication & user roles
│   ├── models.py        # CustomUser with role field
│   ├── serializers.py   # RegisterSerializer
│   ├── views.py         # RegisterView
│   └── urls.py
│
├── courses/             # Core LMS logic
│   ├── models.py        # Course, Lesson, Assignment, Submission
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
│
└── frontend/            # Excalidraw-style UI
    ├── index.html       # Login page
    ├── register.html    # Registration page
    ├── courses.html     # Course listing + creation
    └── assignments.html # Assignment submission
```

---

## 🔗 API Endpoints

### Authentication
| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/accounts/register/` | Register new user |
| `POST` | `/api/accounts/token/` | Login (get JWT) |
| `POST` | `/api/accounts/token/refresh/` | Refresh access token |

### Courses
| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/courses/` | List all courses |
| `POST` | `/api/courses/` | Create course (instructor only) |

### Lessons
| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/courses/lessons/` | List all lessons |
| `POST` | `/api/courses/lessons/` | Create lesson |

### Assignments
| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/courses/assignments/` | List all assignments |
| `POST` | `/api/courses/assignments/` | Create assignment |

### Submissions
| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/courses/submissions/` | Submit assignment (student only) |

---

## 🚧 Future Improvements

- [ ] Add grading system for instructors
- [ ] File upload for assignments (PDFs, images)
- [ ] Email notifications on assignment submission
- [ ] Student dashboard with progress tracking
- [ ] Instructor analytics (completion rates, avg scores)
- [ ] Search and filter for courses
- [ ] Dark mode toggle
- [ ] Payment integration for premium courses
- [ ] Deployment to Render / Railway / AWS

---


---



