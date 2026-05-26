import secrets
from pathlib import Path
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, Response
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from db.models import Message
from db.database import SessionLocal, select

from llm.history import History
from llm.builder import Builder
from db.database import engine
from db.models import Base

app = FastAPI()

Base.metadata.create_all(bind=engine)


class MessageRequest(BaseModel):
    message: str


origins = ["*"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_DIR = Path(__file__).resolve().parent

app.mount("/app/static", StaticFiles(directory=(BASE_DIR / "static")), name="static")
templates = Jinja2Templates(directory=(BASE_DIR / "templates"))


@app.get("/", response_class=HTMLResponse)
async def root(request: Request):
    with SessionLocal() as db:
        stmt = select(Message).order_by(Message.id.asc())
        db_messages = db.execute(stmt).scalars().all()
        
        messages = [
                {"id": m.id,
                "role": m.role,
                "content": m.content}
                for m in db_messages
        ]

    return templates.TemplateResponse(request=request, name="index.html", context={'messages': messages})

def generate_csrf_token():
    return secrets.token_hex(32)


@app.get("/csrf-token")
def get_csrf_token(response: Response):
    token = generate_csrf_token()
    response.set_cookie(key="csrftoken", value=token, httponly=False)
    return {"csrf_token": token}

@app.post("/api_save_message")
async def save_message(message: MessageRequest):
    History.create_message(1, "user", message.message)
    

@app.post("/api_get_response")
async def get_response():
    ai_response = Builder.response_llm()
    return {'status': "ok", "response": ai_response}
