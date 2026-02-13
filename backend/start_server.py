import uvicorn
import os
import sys
from pathlib import Path
from init_db import create_tables, create_admin_user

# Add the app directory to the Python path
app_dir = Path(__file__).parent / "app"
sys.path.insert(0, str(app_dir))

if __name__ == "__main__":
    print("Starting Task Management API Server...")
    print("Database URL configured.")
    print("Initializing database...")
    create_tables()
    create_admin_user()
    print("Visit http://localhost:8000/docs for API documentation")
    print("Press Ctrl+C to stop the server")

    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=int(os.getenv("PORT", 8000)),
        reload=os.getenv("DEBUG", "False").lower() == "true"
    )