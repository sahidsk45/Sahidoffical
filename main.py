from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="AI Viral Factory Render API",
    version="1.0.0"
)

class RenderRequest(BaseModel):
    script: str
    language: str = "Hindi"
    duration: int = 30
    aspect_ratio: str = "9:16"

@app.get("/")
def home():
    return {
        "service": "AI Viral Factory",
        "status": "online"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/render")
def render_video(request: RenderRequest):
    if not request.script.strip():
        raise HTTPException(
            status_code=400,
            detail="Script cannot be empty"
        )

    raise HTTPException(
        status_code=501,
        detail="Video renderer is not configured yet."
    )
  
