from fastapi import FastAPI
from router import router

app = FastAPI(
    title="Insurance API con FastAPI",
    description="Prediccion de Insurance con Fast Api",
    version="1.0.0"
)

app.include_router(router.router)

@app.get("/")
def index():
    return {
        # "name": "kagari"
        "title": "Fastapi insurance api V 1.0",
        "message": "API Insurance"
        }

# Base.metadata.create_all(engine)