import json
import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()
DB_FILE = "users.json"

def load_users():
    if not os.path.exists(DB_FILE):
        return {}
    try:
        with open(DB_FILE, "r") as f:
            return json.load(f)
    except:
        return {}

def save_users(users):
    with open(DB_FILE, "w") as f:
        json.dump(users, f, indent=4)


class UserIn(BaseModel):
    username: str
    password: str

@app.post("/register")
async def register(user: UserIn):
    users = load_users()
    if user.username in users:
        raise HTTPException(status_code=400, detail="Уже есть такой!")

    users[user.username] = {"username": user.username, "password": user.password}
    save_users(users)
    return {"status": "OK", "message": f"Юзер {user.username} создан!"}


@app.get("/")
def home():
    return {"message": "Работает! Иди в /docs"}


@app.post("/login")
async def login(user: UserIn):
    users = load_users()

    if user.username not in users:
        raise HTTPException(status_code=404, detail="Пользователь не найден")

    stored_user = users[user.username]
    if stored_user["password"] != user.password:
        raise HTTPException(status_code=401, detail="Неверный пароль")


    return {"status": "Success", "message": f"Добро пожаловать, {user.username}!"}