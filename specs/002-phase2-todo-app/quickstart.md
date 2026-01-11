# Quickstart

## Local Development Setup

### Prerequisites
- Python 3.11+
- Node.js 18+ (LTS recommended)
- PostgreSQL server (e.g., Neon serverless)

### Backend Setup
1.  Navigate to the `backend` directory:
    ```bash
    cd backend
    ```
2.  Create and activate a Python virtual environment:
    ```bash
    python -m venv venv
    .\venv\Scripts\activate # On Windows
    # source venv/bin/activate # On macOS/Linux
    ```
3.  Install Python dependencies:
    ```bash
    pip install -r requirements.txt
    ```
4.  Create a `.env` file in the `backend/` directory. This file should contain your database connection string and a secret key for JWT:
    ```
    DATABASE_URL="postgresql://user:password@host:port/database_name?sslmode=require"
    SECRET_KEY="your-super-secret-key-for-jwt" # Use a strong, random key!
    ```
    (Replace `DATABASE_URL` with your Neon connection string and `SECRET_KEY` with a strong random string).
5.  Set up database migrations (if models change, you'll run `alembic revision --autogenerate -m "Your message"` first):
    ```bash
    alembic upgrade head
    ```
    (This will create the User and Todo tables in your database).
6.  Start the FastAPI backend server:
    ```bash
    uvicorn src.main:app --reload
    ```
    The backend should be running on `http://localhost:8000`.

### Frontend Setup
1.  Navigate to the `frontend` directory:
    ```bash
    cd frontend
    ```
2.  Initialize the Next.js application (if not already done). If you encounter issues, ensure your `frontend` directory is empty except for `.gitignore`.
    ```bash
    npx create-next-app@latest . --ts --eslint --tailwind --app --import-alias "@/*" --src-dir
    ```
    (Follow prompts, or use flags for non-interactive setup if preferred).
3.  Install Node.js dependencies:
    ```bash
    npm install
    ```
4.  Create a `.env.local` file in the `frontend/` directory. This tells the Next.js app where your backend API is:
    ```
    NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
    ```
    (Ensure this matches your backend server's address).
5.  Start the Next.js frontend development server:
    ```bash
    npm run dev
    ```
    The frontend should be running on `http://localhost:3000`.

## Running the Full Application
1.  Ensure your backend server is running (`cd backend && uvicorn src.main:app --reload`).
2.  Ensure your frontend server is running (`cd frontend && npm run dev`).
3.  Open your browser to `http://localhost:3000`.
4.  You can now sign up, sign in, and manage your todos!
