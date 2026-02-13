# Primetrade.ai - Task Management System

A full-stack task management application with authentication and role-based access control.

## Project Structure

- `backend/` - FastAPI backend with SQLite database
- `frontend/` - React frontend application

## Features

- User authentication and authorization
- Role-based access control (RBAC)
- CRUD operations for tasks
- Secure JWT-based authentication
- Responsive web interface

## Demo Screenshots

The following screenshots demonstrate the key features of the application:

### Login Interface
![Login Screen](img/login_screen.png)
*Secure login with role-based access options (Admin/User/HR Demo)*

### Dashboard
![Dashboard](img/dashboard.png)
*Personalized dashboard for managing tasks and viewing profile information*

### Task Management
![Task List](img/task_list.png)
*View and manage your current list of trading tasks*

### Creating a Task
![Create Task](img/create_task.png)
*Interface for creating new tasks with priority settings*

## Tech Stack

### Backend
- Python 3.11+
- FastAPI
- SQLAlchemy
- SQLite
- JWT for authentication

### Frontend
- React
- Vite
- Axios for API calls
- React Router for navigation

## Getting Started

### Prerequisites

- Python 3.11+ (for backend)
- Node.js 18+ and npm (for frontend)

### Backend Setup

1. Navigate to the backend directory:
   ```bash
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
   copy .env.example .env  # On Windows: copy .env.example .env
   # Edit .env with your configuration
   ```

5. Run the backend server:
   ```bash
   python start_server.py
   ```

The backend will be available at `http://localhost:8000`.

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Create a `.env` file in the frontend directory:
   ```
   VITE_API_BASE_URL=http://localhost:8000
   ```

4. Run the frontend development server:
   ```bash
   npm run dev
   ```

The frontend will be available at `http://localhost:5173`.

## Default Credentials

- Username: `admin`
- Password: `Admin@123`

## API Documentation

Backend API documentation is available at `http://localhost:8000/docs`.