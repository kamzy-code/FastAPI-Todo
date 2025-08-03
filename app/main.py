from fastapi import FastAPI, Query, Path, Body, HTTPException
from app.models.todoModels import CreateTodo, Todo, TodoUpdate, Priority
from typing import List
    
todos: List[Todo] = [
    Todo(todo_id=1, todo_name="Write documentation", todo_description="Write API docs for the backend", priority=Priority.HIGH),
    Todo(todo_id=2, todo_name="Fix login bug", todo_description="Resolve error when user submits wrong credentials", priority=Priority.MEDIUM),
    Todo(todo_id=3, todo_name="Design logo", todo_description="Create logo for the mobile app", priority=Priority.LOW),
    Todo(todo_id=4, todo_name="Deploy to Render", todo_description="Deploy backend service to Render for testing", priority=Priority.HIGH),
]

api = FastAPI()

@api.get('/')
def test():
    return {'message': 'Hello FastAPI'}

@api.get('/api/todo', response_model=List[Todo])
def get_all_todo (limit: int = Query(default=2, description='Page limit'), page: int = Query(default=1, description='Page number'), ):
    start = (page - 1) * limit 
    end = start + limit
    return todos[start:end:1]

@api.get('/api/todo/{todo_id}', response_model=Todo)
def get_todo (todo_id: int = Path(..., description='Required todod ID')):
    for todo in todos:
        if todo.todo_id == todo_id:
            return todo
    raise HTTPException(404, "Todo item not found")

@api.post('/api/todo', response_model=Todo)
def create_todo (todo: CreateTodo = Body(..., description='Create todo data')):
    new_todo_id = max (todo.todo_id for todo in todos) + 1
    
    new_todo = Todo(todo_id=new_todo_id, todo_name=todo.todo_name, todo_description=todo.todo_description, priority=todo.priority)
    
    todos.append(new_todo)
    return new_todo

@api.put('/api/todo/{todo_id}', response_model=Todo)
def update_todo (todo_id: int = Path(..., description='Updated todo ID'), todo_data: TodoUpdate = Body(..., description='Update data') ):
    for todo in todos:  
        if todo.todo_id == todo_id:
            if todo_data.todo_name is not None:
                todo.todo_name = todo_data.todo_name
            if todo_data.todo_description is not None:
                todo.todo_description = todo_data.todo_description
            if todo_data.priority is not None:
                todo.priority = todo_data.priority
            return todo
    raise HTTPException(404, "Todo item not found")

@api.delete('/api/todo/{todo_id}', response_model=Todo)
def update_todo (todo_id: int = Path(..., description='Updated todo ID') ):
    for index, todo in enumerate(todos):  
        if todo.todo_id == todo_id:
            deleted_todo = todos.pop(index)
            return deleted_todo
    raise HTTPException(404, "Todo item not found")

