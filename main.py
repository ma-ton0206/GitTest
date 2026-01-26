from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Hello World"}

#feature/gittest_firstで作成
def insert_data(data: dict):
    return data