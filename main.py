from fastapi import FastAPI
from controllers.water_controller import router
from core import firebase  # initializes Firebase

app = FastAPI()

app.include_router(router)

@app.get("/")
def root():
    return {"message": "API running"}