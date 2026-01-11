from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select, SQLModel
from typing import List, Optional

from ..database import get_db
from ..models.todo import Todo
from ..models.user import User # To link todos to users
from .deps import get_current_active_user # To get current authenticated user

router = APIRouter()

# --- Pydantic/SQLModel Schemas ---

# Schema for creating a todo (input)
class TodoCreate(SQLModel):
    title: str
    description: Optional[str] = None

# Schema for reading a todo (output)
class TodoRead(SQLModel):
    id: int
    title: str
    description: Optional[str] = None
    completed: bool

# Schema for updating a todo (input)
class TodoUpdate(SQLModel):
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None

@router.post("/todos/", response_model=TodoRead)
def create_todo(
    todo: TodoCreate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    # Create a new Todo instance from the input, linking it to the current user
    db_todo = Todo.model_validate(todo, update={"owner_id": current_user.id})
    db.add(db_todo)
    db.commit()
    db.refresh(db_todo)
    return db_todo

@router.get("/todos/", response_model=List[TodoRead])
def read_todos(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    todos = db.exec(select(Todo).where(Todo.owner_id == current_user.id)).all()
    return todos

@router.put("/todos/{todo_id}", response_model=TodoRead)
def update_todo(
    todo_id: int,
    todo: TodoUpdate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    db_todo = db.exec(
        select(Todo).where(Todo.id == todo_id, Todo.owner_id == current_user.id)
    ).first()
    if not db_todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found or you don't have permission"
        )
    
    # Update fields from the request, only if they are provided
    todo_data = todo.model_dump(exclude_unset=True)
    for key, value in todo_data.items():
        setattr(db_todo, key, value)
    
    db.add(db_todo)
    db.commit()
    db.refresh(db_todo)
    return db_todo

@router.delete("/todos/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(
    todo_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    db_todo = db.exec(
        select(Todo).where(Todo.id == todo_id, Todo.owner_id == current_user.id)
    ).first()
    if not db_todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found or you don't have permission"
        )
    
    db.delete(db_todo)
    db.commit()
    return {"message": "Todo deleted successfully"}
