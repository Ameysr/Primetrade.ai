# Task Management API

A secure, scalable task management API with authentication and role-based access.

## Features

- User authentication and authorization
- Role-based access control (RBAC)
- CRUD operations for tasks
- Secure JWT-based authentication
- RESTful API design

## Tech Stack

- Python 3.11+
- FastAPI
- SQLAlchemy
- SQLite (for simplicity)
- JWT for authentication

## Local Development

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

5. Run the application:
   ```bash
   python start_server.py
   ```

The API will be available at `http://localhost:8000` and documentation at `http://localhost:8000/docs`.

## Deployment to Render

This application is configured for deployment to Render.

1. Create a new Web Service on Render
2. Connect your GitHub repository
3. Set the root directory to `/backend`
4. Set the runtime to Python
5. Add environment variables in the Render dashboard:
   - `DATABASE_URL`: `sqlite:///./task_management.db`
   - `SECRET_KEY`: your secret key
   - `ADMIN_USERNAME`: admin
   - `ADMIN_EMAIL`: admin@gmail.com
   - `ADMIN_PASSWORD`: Admin@123

Note: For persistent data, consider using PostgreSQL instead of SQLite for production deployments.

## Default Credentials

- Username: `admin`
- Password: `Admin@123`

## API Documentation

After deployment, API documentation is available at `/docs` endpoint.