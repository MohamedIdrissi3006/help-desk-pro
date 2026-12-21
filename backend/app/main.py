from fastapi import FastAPI

app = FastAPI(title="HelpDeskPro")

@app.get("/health")
def health():
    return {"status": "ok"}