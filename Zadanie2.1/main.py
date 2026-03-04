from models import *
from fastapi import FastAPI

feedbackStorage : list[Feedback] = []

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

@app.post("/feedback")
def receive_feedback(feedback: Feedback):
    feedbackStorage.append(feedback)
    return{
        "message": f"Feedback received. Thank you, {feedback.name}"
    }