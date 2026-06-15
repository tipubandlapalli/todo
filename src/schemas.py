from pydantic import BaseModel, Field


class TodosRequest(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    description: str = Field(min_length=3, max_length=100)
    complete: bool = False
