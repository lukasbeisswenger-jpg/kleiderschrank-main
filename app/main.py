from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlmodel import Session

from .auth.auth_router import router as auth_router
from .external.router import router as external_router
from .repo.db import create_db_and_tables, engine
from .routers.items import router as items_router
from .services.users_service import UsersService

BASE_PATH = Path(__file__).resolve().parent

app = FastAPI(title="Digitaler Kleiderschrank", version="0.1.0")

app.mount("/static", StaticFiles(directory=BASE_PATH / "static"), name="static")
templates = Jinja2Templates(directory=str(BASE_PATH / "templates"))


@app.on_event("startup")
def on_startup() -> None:
    """Initialise database and seed required data."""
    create_db_and_tables()
    with Session(engine) as session:
        UsersService(session).ensure_seed_user("demo", "demo123")


@app.get("/", response_class=HTMLResponse)
def homepage(request: Request) -> HTMLResponse:
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
        },
    )


app.include_router(items_router)
app.include_router(auth_router, prefix="/auth")
app.include_router(external_router, prefix="/external")
