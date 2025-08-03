# 📝 Todo API Backend with FastAPI

A simple and robust **Todo Backend Application** built with [FastAPI](https://fastapi.tiangolo.com/) for learning and practicing modern Python web development.

This project demonstrates key FastAPI features such as:
- Path and query parameters
- Pydantic models and validation
- API documentation with Swagger and ReDoc
- Dependency injection
- Modular project structure
- Environment isolation with `venv`

---

## 🚀 Features

- ✅ Create, Read, Update, and Delete (CRUD) Todo items  
- 🛡️ Input validation using Pydantic  
- 🌐 Auto-generated interactive API docs (Swagger UI & ReDoc)  
- 📦 Well-structured and scalable project layout  
- 📄 Example data models using `Field()` for enhanced schema documentation  

---

## 📁 Project Structure

todo-backend/
│
├── app/
│ ├── main.py # FastAPI app entry point
│ ├── models/ # Pydantic data models
│ │ └── todo_models.py
│ └── init.py
│
├── venv/ # Python virtual environment (gitignored)
├── requirements.txt # Project dependencies
├── .gitignore # Files/folders ignored by Git
└── README.md # You’re reading this


You can interact with the API at:  
**http://localhost:8000/docs** → Swagger UI  
**http://localhost:8000/redoc** → ReDoc  

Example routes:
- `GET /api/todo` – Retrieve all todos
- `POST /api/todo` – Create a new todo
- `GET /api/todo/{todo_id}` – Get a specific todo
- `PUT /api/todo/{todo_id}` – Update a todo
- `DELETE /api/todo/{todo_id}` – Delete a todo