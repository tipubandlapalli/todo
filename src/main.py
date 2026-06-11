from fastapi import FastAPI
from src import models
from src.database import engine

app = FastAPI()

models.Base.metadata.create_all(bind=engine)  