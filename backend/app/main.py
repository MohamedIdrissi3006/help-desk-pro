from fastapi import FastAPI
from app.routers import auth_router
app = FastAPI(title="HelpDeskPro")


@app.get("/health")
def health():
    return {"status": "ok"}


app.include_router(auth_router.router)