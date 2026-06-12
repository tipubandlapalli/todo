from fastapi import FastAPI, Depends, HTTPException , status, Path
from typing import Annotated 
from sqlalchemy.orm import Session 

from src import models
from src.models import Todos
from src.database import engine, SessionLocal

app = FastAPI()

models.Base.metadata.create_all(bind=engine)  

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_connection = Annotated[Session, Depends(get_db)]

@app.get("/")
async def home(db: db_connection):
    return "hello world"  
 
@app.get("/todos") 
async def get_all_todos(db: db_connection): 
    return db.query(Todos).all() 

@app.get("/todos/{todo_id}",status_code=status.HTTP_200_OK)
async def get_todo_byid(db: db_connection, todo_id: int = Path(gt=0)):
    todo_model = db.query(Todos).filter(Todos.id == todo_id).first()
    if todo_model is not None:
        return todo_model
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Todo not found') 

