from fastapi import FastAPI

app = FastAPI()

@app.post("/calculate")
def calculate_sum(num1: float, num2: float):
    return {"result": num1 + num2}
