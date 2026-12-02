
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse

from app.routes.chat import router


BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(
    title="NEXORA AI",
    description="AI Chat Application powered by Groq and LangChain",
    version="1.0.0"
)

# Static files
app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "static"),
    name="static"
)

# HTML templates
templates = Jinja2Templates(
    directory=BASE_DIR / "templates"
)

# API routes
app.include_router(router, prefix="/api")


# Homepage
@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
    )


# Health check
@app.get("/health")
def health():
    return {"status": "running"}
