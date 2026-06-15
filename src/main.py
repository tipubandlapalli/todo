from fastapi import FastAPI

from src import models
from src.database import engine
from src.routes import auth, todos


app = FastAPI()


@app.get("/")
def home():
    return {"message": "Todo API is running"}


models.Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(todos.router)
