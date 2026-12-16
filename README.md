# User Authentication System – FastAPI

## Project Overview

The **User Authentication System** is a web-based application developed using Python and FastAPI. It allows users to register, log in, and securely access protected pages using JSON Web Tokens (JWT).

This project was developed as a practical learning project to understand authentication, password hashing, JWT token generation, token validation, and protected routes in FastAPI.

## Technologies Used

- Python
- FastAPI
- MySQL
- SQLAlchemy ORM
- Jinja2 Templates
- HTML
- CSS
- JWT (JSON Web Token)
- Password Hashing (`pwdlib`)

## Features

- User Registration
- User Login
- Password Hashing
- Duplicate Username and Email Validation
- JWT Token Generation
- JWT Token Validation
- HTTP-only Cookie-based Token Storage
- Protected Dashboard Page
- Protected User Profile Page
- User Logout
- Token Expiration Handling

## Authentication Workflow

1. A new user registers with a username, email, and password.
2. The password is hashed before storing it in the database.
3. The registered user logs in using their credentials.
4. The application verifies the password.
5. A JWT token is generated after successful login.
6. The token is stored in an HTTP-only cookie.
7. Protected routes validate the JWT before allowing access.
8. Users can log out by deleting the authentication cookie.

## Project Structure

```text
User_Authentication_System/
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
├── .env
├── .gitignore
└── requirements.txt
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd User_Authentication_System
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the project directory:

```env
SECREAT_KEY=your_secret_key
ALGORITHM=HS256
```

Configure your MySQL database connection in `database.py` according to your local database settings.

**Important:** Never upload your actual `.env` file or database credentials to GitHub.

### 7. Run the Application

```bash
uvicorn main:app --reload
```

Open your browser:

```text
http://127.0.0.1:8000
```

## Learning Outcomes

Through this project, I gained practical experience in:

- Implementing user r
- egistration and login functionality.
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
- User Account Management
- Improved Security and Validation

## Author

**Gopi Dintakurti**

GitHub: [gopi-dintakurti]([https://github.com/gopi-dintakurt](https://github.com/gopi-dintakurti/FastAPI-JWT-Authentication-System/tree/main)i)

LinkedIn: [Gopi Dintakurti](https://www.linkedin.com/in/gopi-dintakurti-51a67433a/)

---

*This project was developed for learning and practicing authentication concepts using FastAPI and JWT.*
