import uvicorn
from fastapi import FastAPI

from database import init_db
from routes.auth import router as auth_router


app = FastAPI(title="Password Reset API")

app.include_router(auth_router, prefix="/auth", tags=["auth"])


@app.on_event("startup")
async def on_startup():
    # Create tables if they don't exist
    await init_db()


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
