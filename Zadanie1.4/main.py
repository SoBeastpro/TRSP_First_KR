from fastapi import FastAPI
from models import User

app = FastAPI()

user = User(
    name="Владислав Хворостянко",
    id=1
)

@app.get("/users")
def get_user():
    return user
