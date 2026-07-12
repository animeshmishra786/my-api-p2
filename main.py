from fastapi import FastAPI
from database import engine, Base
import models.user
from routes.users import router as users_router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(users_router)

@app.get("/health")
def health():
    return {"status": "ok"}
