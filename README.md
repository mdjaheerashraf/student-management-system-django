# 🎓 Student Management System — Django

A full-stack **Student Management System** developed using **Python and Django** for managing student records through a web-based interface.

The application implements complete **CRUD (Create, Read, Update, Delete)** functionality along with user authentication and a structured Django project architecture.

---

## 📌 Overview

The Student Management System provides an organized way to manage student information through a simple and user-friendly web interface.

The project demonstrates practical implementation of:

- Django framework fundamentals
- MVC/MVT architecture
- Database integration using SQLite
- CRUD operations
- Django forms
- User authentication
- Template-based frontend development
- Static file management
- URL routing
- Database migrations

---

## ✨ Features

### 👨‍🎓 Student Management

- ➕ Add new students
- 📋 View student records
- 👤 View individual student details
- ✏️ Update student information
- 🗑️ Delete student records

### 🔐 User Authentication

- 📝 User registration
- 🔑 User login
- 🚪 User logout
- 🔄 Password reset functionality

### 🎨 Web Interface

- Clean and simple user interface
- Django template-based frontend
- HTML and CSS styling
- Structured navigation between application pages
- Responsive web interface

---

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| 🐍 **Python** | Backend programming |
| 🌐 **Django** | Web application framework |
| 🗄️ **SQLite** | Database |
| 🧱 **HTML5** | Frontend structure |
| 🎨 **CSS3** | Frontend styling |

---

## 🏗️ Project Structure

```text
student-management-system-django/
│
├── student/
│   ├── migrations/
│   │   ├── 0001_initial.py
│   │   ├── 0002_...
│   │   └── 0003_...
│   │
│   ├── static/
│   │   └── ...
│   │
│   ├── templates/
│   │   └── student/
│   │       ├── home.html
│   │       ├── login.html
│   │       ├── register.html
│   │       ├── password_reset.html
│   │       ├── password_reset_done.html
│   │       ├── password_reset_confirm.html
│   │       ├── password_reset_complete.html
│   │       ├── student_detail.html
│   │       ├── update_student.html
│   │       └── delete_student.html
│   │
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── student_management/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── .gitignore
├── manage.py
└── README.md
```

---

## 🔄 Application Workflow

```text
User
  │
  ▼
Registration / Login
  │
  ▼
Home / Student Management
  │
  ├── Add Student
  │
  ├── View Students
  │
  ├── View Student Details
  │
  ├── Update Student
  │
  └── Delete Student
```

---

## 🗃️ CRUD Operations

The application demonstrates the complete CRUD workflow:

| Operation | Functionality |
|-----------|---------------|
| **Create** | Add a new student record |
| **Read** | View student records and details |
| **Update** | Modify existing student information |
| **Delete** | Remove student records |

---

## 🔐 Authentication

The project uses Django's authentication functionality to provide user account management.

Available authentication features include:

- User registration
- User login
- User logout
- Password reset
- Password reset confirmation

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/mdjaheerashraf/student-management-system-django.git
```

### 2. Navigate to the project directory

```bash
cd student-management-system-django
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

#### Windows

```bash
venv\Scripts\activate
```

#### macOS / Linux

```bash
source venv/bin/activate
```

### 5. Install Django

```bash
pip install django
```

### 6. Apply database migrations

```bash
python manage.py migrate
```

### 7. Start the development server

```bash
python manage.py runserver
```

### 8. Open the application

Visit:

```text
http://127.0.0.1:8000/
```

---

## 🧪 Testing

Django's testing framework is included in the project.

Run the tests using:

```bash
python manage.py test
```

---

## 📚 What I Learned

Through this project, I gained practical experience with:

- Building web applications using Django
- Creating Django models and database migrations
- Working with Django forms
- Implementing CRUD functionality
- Handling URL routing and views
- Creating reusable templates
- Implementing user authentication
- Managing static files
- Working with SQLite databases
- Structuring a Django project
- Using Git and GitHub for version control

---

## 🚀 Future Improvements

Potential improvements for future versions include:

- 🔎 Student search and filtering
- 📊 Student dashboard and statistics
- 📄 Pagination for student records
- 📱 Improved responsive design
- 🖼️ Student profile images
- 📥 Export student records
- ☁️ Production deployment

---

## 📸 Screenshots

Screenshots of the application can be added here to showcase the user interface and major features.

### Login

<img width="1887" height="919" alt="image" src="https://github.com/user-attachments/assets/9d14068c-951f-496c-9f04-9c067c9bd0aa" />

### Student Dashboard

<img width="1874" height="914" alt="image" src="https://github.com/user-attachments/assets/200c584d-ad48-4018-85c3-9bb489caad7a" />


### Add Student

<img width="1895" height="916" alt="image" src="https://github.com/user-attachments/assets/d7be038a-1f4a-4252-9a0b-a6fc14808825" />


### Student Dashboard

<img width="1916" height="912" alt="image" src="https://github.com/user-attachments/assets/64d43229-f02d-481c-9df4-4ab5ecd39287" />


### View Student Details

<img width="1919" height="918" alt="image" src="https://github.com/user-attachments/assets/7c1caf9e-eeb8-4e7f-9501-21ec6b69001b" />


---

## 🎯 Project Purpose

This project was developed as a practical implementation of **Python and Django web development**, focusing on database-driven applications, CRUD operations, authentication, and frontend-backend integration.

---

## 👨‍💻 Author

### MD JAHEER ASHRAF

**Python Full Stack Developer | Software Engineer**

GitHub:  
https://github.com/mdjaheerashraf

---

## ⭐ Support

If you find this project useful or interesting, consider giving the repository a ⭐ on GitHub.
