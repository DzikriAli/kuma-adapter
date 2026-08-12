from fastapi import FastAPI
from app.routes import router

app = FastAPI(
    title="Kuma Adapter",
    version="1.0.0"
)

app.include_router(router)

@app.get("/")
def root():
    return {
        "success": True,
        "message": "Kuma Adapter is running"
    }