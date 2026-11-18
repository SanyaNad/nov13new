from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

app = FastAPI(title="Клуб будущего")
templates = Jinja2Templates(directory="templates")

events = [
    {
        "id": 1,
        "title": "Создание игр",
        "direction": "Информатика",
        "seats": 5,
        "status": "Открыта"
    },
{
        "id": 2,
        "title": "Космический квест",
        "direction": "Информатика",
        "seats": 0,
        "status": "Регистрация завершена"
    },
    {
        "id": 3,
        "title": "Создание роботов",
        "direction": "Инженерия",
        "seats": 6,
        "status": "Открыта"
    }
]

class Event(BaseModel):
    id: int
    title: str
    direction: str
    seats: int
    status: str

@app.get("/api/events", response_model=list[Event])
def get_events():
    return events

@app.get("/api/events/open", response_model=list[Event])
def get_event_open():
    open_events = [
        event for event in events
        if event["status"] == "Открыта"
    ]

    if not open_events:
        raise HTTPException(
            status_code=404,
            detail="Нет открытых мероприятий"
        )

    return open_events

@app.get("/", response_class=HTMLResponse)
def get_index(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"events": events}
    )