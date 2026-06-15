from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path, status
from sqlalchemy.orm import Session

from src.database import get_db
from src.models import Todos
from src.schemas import TodosRequest

router = APIRouter(tags=["todos"])

db_connection = Annotated[Session, Depends(get_db)]


@router.get("/")
def home():
    return {"message": "Todo API is running"}


@router.get("/todos")
def get_all_todos(db: db_connection):
    return db.query(Todos).all()


@router.get("/todos/{todo_id}", status_code=status.HTTP_200_OK)
def get_todo_by_id(db: db_connection, todo_id: int = Path(gt=0)):
    todo_model = db.query(Todos).filter(Todos.id == todo_id).first()
    if todo_model is not None:
        return todo_model
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Todo not found",
    )


@router.post("/todos", status_code=status.HTTP_201_CREATED)
def create_todo(db: db_connection, todo_request: TodosRequest):
    todo_model = Todos(**todo_request.model_dump())

    db.add(todo_model)
    db.commit()
    db.refresh(todo_model)
    return todo_model



@router.put("/todos/{todo_id}")
def edit_todo(
    db: db_connection,
    todo_request: TodosRequest,
    todo_id: int = Path(gt=0),
):
    todo_model = db.query(Todos).filter(Todos.id == todo_id).first()
    if todo_model is not None:
        todo_model.title = todo_request.title
        todo_model.description = todo_request.description
        todo_model.complete = todo_request.complete
        db.commit()
        db.refresh(todo_model)
        return todo_model
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Todo not found",
    )


@router.delete("/todos/{todo_id}")
def delete_todo(db: db_connection, todo_id: int = Path(gt=0)):
    todo_model = db.query(Todos).filter(Todos.id == todo_id).first()
    if todo_model is not None:
        db.delete(todo_model)
        db.commit()
        return {"message": "Todo deleted"}
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Todo not found",
    )
