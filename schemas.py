from pydantic import BaseModel, ConfigDict


class TodoBase(BaseModel):
    title: str
    description: str | None = None
    completed: bool | None = None


class todoCreate(TodoBase):
    pass


class Todo(TodoBase):
    id: int
    model_config = ConfigDict(from_attributes=True)