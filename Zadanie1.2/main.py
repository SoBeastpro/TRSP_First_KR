from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Модель входных данных
class Numbers(BaseModel):
    num1: float
    num2: float

@app.post("/calculate")
def calculate_sum(data: Numbers):
    result = data.num1 + data.num2
    return {"result": result}
