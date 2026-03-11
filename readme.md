# Student & College Management API

This project is a **REST API built using Django and Django REST Framework** to manage student and college information.
The API allows users to perform operations like creating, updating, retrieving and deleting records for both students and colleges.

The project also includes authentication, search functionality and pagination for better API usability.

---

## 🚀 Technologies Used

* Python
* Django
* Django REST Framework
* SQLite Database
* Postman (for API testing)

---

## 📌 Main Functionalities

* Manage student records
* Manage college records
* CRUD operations through REST APIs
* Pagination for large student lists
* Search students by name
* Email and phone validation
* JWT based authentication

---

## 📂 Data Models

### College Model

| Field      | Description                           |
| ---------- | ------------------------------------- |
| id         | Unique identifier                     |
| name       | Name of the college                   |
| address    | College address                       |
| city       | City where the college is located     |
| created_at | Date and time when record was created |

---

### Student Model

| Field      | Description           |
| ---------- | --------------------- |
| id         | Unique identifier     |
| name       | Student name          |
| age        | Student age           |
| email      | Student email address |
| phone      | Contact number        |
| created_at | Record creation time  |
| college    | Reference to college  |

---

## 🔗 API Routes

### Student Endpoints

| Method | URL                 | Purpose                |
| ------ | ------------------- | ---------------------- |
| POST   | /api/students/      | Add new student        |
| GET    | /api/students/      | Fetch all students     |
| GET    | /api/students/{id}/ | Fetch specific student |
| PUT    | /api/students/{id}/ | Modify student details |
| DELETE | /api/students/{id}/ | Remove student         |

Additional queries:

Search student

/api/students/?search=student_name

Pagination

/api/students/?page=2

---

### College Endpoints

| Method | URL                 | Purpose            |
| ------ | ------------------- | ------------------ |
| POST   | /api/colleges/      | Create college     |
| GET    | /api/colleges/      | List colleges      |
| GET    | /api/colleges/{id}/ | Get single college |
| PUT    | /api/colleges/{id}/ | Update college     |
| DELETE | /api/colleges/{id}/ | Delete college     |

---

## ⚙️ Running the Project

### Step 1: Clone repository

git clone https://github.com/yourusername/college-management-api.git

cd college-management-api

---

### Step 2: Create virtual environment

python -m venv venv

Activate environment

Windows

venv\Scripts\activate

Mac/Linux

source venv/bin/activate

---

### Step 3: Install required packages

pip install -r requirements.txt

---

### Step 4: Apply database migrations

python manage.py makemigrations
python manage.py migrate

---

### Step 5: Start development server

python manage.py runserver

The application will run on:

http://127.0.0.1:8000/

---

## 🔐 Authentication

JWT authentication is used to secure API endpoints.

Token can be generated using:

POST /api/token/

Example request body

{
"username": "admin",
"password": "password"
}

After receiving the token, it can be used in API requests through the **Authorization header**.

---

## 🧪 API Testing

All APIs were tested using **Postman** to verify functionality such as:

* Authentication
* CRUD operations
* Pagination
* Search functionality

---

## 👨‍💻 Developer

Aditya Kumar Singh
BTech – Cloud Technology and Information Security
Ajeenkya DY Patil University

GitHub: https://github.com/AdityaSingh0472
