from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routers import news

app = FastAPI()

# 允许来源
origins = [
    "http://localhost",
    "http://localhost:8080",
    "http://fronted-domain.com",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Hello FastAPI"}

app.include_router(news.router)