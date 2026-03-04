from models import User
from fastapi import FastAPI

async def isAdult(age:int):
    return age>=18

app = FastAPI()

@app.get("/")
async def root():
    return {"message":"Домашняя страница"}

@app.post("/user")
def process_user(user: User):
    is_adult = user.age >= 18
    return {
        "name": user.name,
        "age": user.age,
        "is_adult": is_adult
    }
