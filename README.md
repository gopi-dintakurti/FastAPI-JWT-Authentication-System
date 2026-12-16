# User Authentication System – FastAPI

## Project Overview

The **User Authentication System** is a web application developed using Python and FastAPI. It allows users to register, log in, and securely access protected pages using JSON Web Tokens (JWT).

This project was developed to gain practical experience with authentication, password hashing, JWT generation, token validation, and protected routes.

## Technologies Used

- Python
- FastAPI
- MySQL
- SQLAlchemy ORM
- Jinja2 Templates
- HTML & CSS
- JWT (JSON Web Token)
- pwdlib (Password Hashing)

## Features

- User Registration
- User Login
- Password Hashing and Verification
- Duplicate Username and Email Validation
- JWT Token Generation
- JWT Token Validation
- HTTP-only Cookie-based Token Storage
- Protected Dashboard
- Protected User Profile
- User Logout
- Token Expiration Handling

## Authentication Workflow

1. Users register with their username, email, and password.
2. Passwords are hashed before being stored in the database.
3. Users log in using their registered credentials.
4. The application verifies the submitted password.
5. A JWT token is generated after successful authentication.
6. The token is stored in an HTTP-only cookie.
7. Protected routes validate the JWT before granting access.
8. Users can log out by deleting the authentication cookie.

## Project Structure

```text
FastAPI-JWT-Authentication-System/
│
├── main.py
├── auth.py
├── models.py
├── database.py
├── dependencies.py
│
├── templates/
│   ├── home.html
│   ├── register.html
│   ├── login.html
│   ├── dashboard.html
│   └── profile.html
│
├── .gitignore
├── .env
└── requirements.txt
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/gopi-dintakurti/FastAPI-JWT-Authentication-System.git
```

### 2. Navigate to the Project Folder

```bash
cd FastAPI-JWT-Authentication-System
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file:

```env
SECREAT_KEY=your_secret_key
ALGORITHM=HS256
```

Configure your MySQL database connection in `database.py`.

**Important:** Never upload your actual `.env` file or database credentials to GitHub.

### 7. Run the Application

```bash
uvicorn main:app --reload
```

Open the application in your browser:

http://127.0.0.1:8000

## Learning Outcomes

Through this project, I gained practical experience in:

- Implementing user registration and login.
- Understanding password hashing and verification.
- Working with JWT authentication.
- Generating and validating JWT tokens.
- Managing authentication cookies.
- Implementing protected routes using FastAPI dependencies.
- Connecting FastAPI with MySQL using SQLAlchemy ORM.

## Future Improvements

- Refresh Token Implementation
- Role-Based Authentication
- Password Reset Functionality
- Improved Security and Validation

## Author

**Gopi Dintakurti**

- GitHub: [FastAPI JWT Authentication System](https://github.com/gopi-dintakurti/FastAPI-JWT-Authentication-System)
- LinkedIn: [Gopi Dintakurti](https://www.linkedin.com/in/gopi-dintakurti-51a67433a/)

---

*Developed as a practical project to learn and implement JWT-based authentication using FastAPI.*
