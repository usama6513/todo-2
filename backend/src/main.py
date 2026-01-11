from dotenv import load_dotenv
load_dotenv() # Load environment variables from .env file

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware # Import CORSMiddleware
from .api import auth as auth_router # Use relative import
from .api import todos as todos_router # Use relative import

app = FastAPI(title="Todo App API")

# --- CORS Configuration ---
# origins = [
#     "http://localhost:3000",  # Frontend development server
# ]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Allow all origins for debugging
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# --- End CORS Configuration ---

app.include_router(auth_router.router, tags=["auth"])
app.include_router(todos_router.router, tags=["todos"]) # Include todos router

@app.get("/")
def read_root():
    return {"message": "Welcome to the Todo API"}
