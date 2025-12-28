from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
from typing import List
from uuid import UUID, uuid4

app = FastAPI(title="Todo List API", version="1.0.0")



class TodoCreate(BaseModel):
    title: str = Field(..., min_length=3)
    description: str | None = None
    completed: bool = False


class TodoUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    completed: bool | None = None


class Todo(TodoCreate):
    id: UUID




todos: List[Todo] = []



@app.post("/todos", response_model=Todo, status_code=status.HTTP_201_CREATED)
def create_todo(todo: TodoCreate):
    new_todo = Todo(id=uuid4(), **todo.model_dump())
    todos.append(new_todo)
    return new_todo


@app.get("/todos", response_model=List[Todo])
def get_all_todos():
    return todos


@app.get("/todos/{todo_id}", response_model=Todo)
def get_todo(todo_id: UUID):
    for todo in todos:
        if todo.id == todo_id:
            return todo
    raise HTTPException(status_code=404, detail="Todo not found")


@app.put("/todos/{todo_id}", response_model=Todo)
def update_todo(todo_id: UUID, updated: TodoUpdate):
    for index, todo in enumerate(todos):
        if todo.id == todo_id:
            updated_data = updated.model_dump(exclude_unset=True)
            updated_todo = todo.model_copy(update=updated_data)
            todos[index] = updated_todo
            return updated_todo
    raise HTTPException(status_code=404, detail="Todo not found")


@app.delete("/todos/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(todo_id: UUID):
    for index, todo in enumerate(todos):
        if todo.id == todo_id:
            todos.pop(index)
            return
    raise HTTPException(status_code=404, detail="Todo not found")
