from fastapi import FastAPI
from routes.user_routes import router
from database.db import create_table

app = FastAPI()

create_table()

app.include_router(router)

@app.get("/")
def root():
    return {"message": "API funcionando"}