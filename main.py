from fastapi import FastAPI

from routers import news

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "Hello FastAPI"}

app.include_router(news.router)