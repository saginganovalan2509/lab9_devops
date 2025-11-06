from fastapi import FastAPI

app= FastAPI()

@app.get("/")
def read_root():
    return {"message": "Привет! Это моё первое приложение на FastAPI"}

@app.get("/hello/{name}")
def read_team(name: str):
    return {"message": f"Привет, {name}!"}