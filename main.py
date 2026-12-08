from fastapi import Depends, FastAPI, HTTPException
from schemas import Todo as TodoSchema, todoCreate
from sqlalchemy.orm import Session
from database import sessionLocal, base, engine
from model import ToDO

base.metadata.create_all(bind=engine)

app = FastAPI()


def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/todos", response_model=TodoSchema)
def create(todo: todoCreate, db: Session = Depends(get_db)):
    db_todo = ToDO(**todo.model_dump())
    db.add(db_todo)
    db.commit()
    db.refresh(db_todo)
    return db_todo


@app.get("/todos", response_model=list[TodoSchema])
def read_todos(db: Session = Depends(get_db)):
    return db.query(ToDO).all()


@app.get("/todos/{todo_id}", response_model=TodoSchema)
def read_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = db.query(ToDO).filter(ToDO.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code=404, detail="sorry,todo not found")
    return todo


@app.put("/todos/{todo_id}", response_model=TodoSchema)
def update_todo(todo_id: int, updated: todoCreate, db: Session = Depends(get_db)):
    todo = db.query(ToDO).filter(ToDO.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code=404, detail="sorry,todo not found")
    for key, value in updated.model_dump().items():
        setattr(todo, key, value)
    db.commit()
    db.refresh(todo)
    return todo
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id:int,db:Session=Depends(get_db)):
    todo = db.query(ToDO).filter(ToDO.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code=404, detail="sorry,todo not found")
    db.delete(todo)
    db.commit()
    return {"message":"Todo deleted successfully"}
