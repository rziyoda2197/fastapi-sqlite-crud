from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
import sqlite3

app = FastAPI()

# Task model
class Task(BaseModel):
    id: int
    title: str
    description: str

# SQLite database connection
conn = sqlite3.connect('tasks.db')
cursor = conn.cursor()

# Create table if not exists
cursor.execute('''
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY,
        title TEXT NOT NULL,
        description TEXT NOT NULL
    )
''')

# Get all tasks
@app.get("/tasks/")
async def get_tasks():
    cursor.execute("SELECT * FROM tasks")
    tasks = cursor.fetchall()
    return [{"id": task[0], "title": task[1], "description": task[2]} for task in tasks]

# Get task by id
@app.get("/tasks/{task_id}")
async def get_task(task_id: int):
    cursor.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
    task = cursor.fetchone()
    if task:
        return {"id": task[0], "title": task[1], "description": task[2]}
    else:
        raise HTTPException(status_code=404, detail="Task not found")

# Create task
@app.post("/tasks/")
async def create_task(task: Task):
    cursor.execute("INSERT INTO tasks (title, description) VALUES (?, ?)", (task.title, task.description))
    conn.commit()
    return {"id": cursor.lastrowid, "title": task.title, "description": task.description}

# Update task
@app.put("/tasks/{task_id}")
async def update_task(task_id: int, task: Task):
    cursor.execute("UPDATE tasks SET title = ?, description = ? WHERE id = ?", (task.title, task.description, task_id))
    conn.commit()
    return {"id": task_id, "title": task.title, "description": task.description}

# Delete task
@app.delete("/tasks/{task_id}")
async def delete_task(task_id: int):
    cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    return {"message": "Task deleted successfully"}
```

Kodni ishga tushirish uchun quyidagilarni amalga oshiring:

1. FastAPI va SQLite kengaytmasini o'rnatingiz.
2. `tasks.db` faylini yaratib, unda CRUD operatsiyalari uchun ma'lumotlar saqlanadi.
3. Kodni ishga tushirib, REST API ni ochib ko'ring.

Kodda quyidagilar mavjud:

* FastAPI bilan REST API yaratilgan.
* CRUD operatsiyalari uchun funksiyalar yaratilgan.
* Task modeli yaratilgan.
* SQLite database bilan aloqa o'rnatilgan.
* CRUD operatsiyalari uchun funksiyalar yaratilgan.
