from enum import IntEnum
from typing import Optional
from pydantic import Field, BaseModel

class Priority(IntEnum):
    LOW = 3
    MEDIUM = 2
    HIGH = 1
    
class TodoBase(BaseModel):
    todo_name : str = Field(..., min_length=3, max_length=512, description='Todo item name' )
    todo_description: str = Field(..., description='Todo item description' )
    priority: Priority = Field( default=Priority.LOW, description='Todo item priority' )

class CreateTodo(TodoBase):
    pass

class Todo(TodoBase):
    todo_id: int = Field(..., description='Todo item unique ID')
    
class TodoUpdate (TodoBase):
    todo_name : Optional[str] = Field(None, min_length=3, max_length=512, description='Todo item name' )
    todo_description: Optional[str] = Field(None, description='Todo item description' )
    priority: Optional[Priority] = Field( None, description='Todo item priority' )