from fastapi import FastAPI
from pydantic import BaseModel
from salimov import funcSalimov

app = FastAPI()

# Модель для эндпоинта /version
class VersionResponse(BaseModel):
    version: str

# Главная страница
@app.get("/")
def root():
    return {"message": "Hello Gruppa320"}

# Эндпоинт версии
@app.get("/version")
def version() -> VersionResponse:
    return VersionResponse(version="0.1.320.1")

# Шаг 7: GET функция для расчета
@app.get("/funcFIO")
def get_funcSalimov(x: int, y: int):
    return {"result": funcSalimov(x, y)}
