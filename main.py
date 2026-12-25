from fastapi import FastAPI, Request, HTTPException, Form
from fastapi.responses import HTMLResponse, RedirectResponse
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

class EventCreate(BaseModel):
    title: str
    seats: int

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

@app.post("/api/events", response_model=Event, status_code=201)
def create_api_event(event: EventCreate):
    if event.seats > 0:
        status = "Открыта"
    else:
        status = "Регистрация завершена"

    new_event = {
        "id": len(events) + 1,
        "title": event.title,
        "direction": "Общее",
        "seats": event.seats,
        "status": status
    }
    events.append(new_event)
    return new_event

@app.get("/", response_class=HTMLResponse)
def get_index(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"events": events}
    )

@app.get("/events/new", response_class=HTMLResponse)
def get_new_event_form(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="new_event.html"
    )

@app.post("/events/new")
def create_event(title: str = Form(), direction: str = Form(), seats: int = Form()):
    if seats > 0:
        status = "Открыта"
    else:
        status = "Регистрация завершена"

    new_event = {
        "id": len(events) + 1,
        "title": title,
        "direction": direction,
        "seats": seats,
        "status": status
    }
    events.append(new_event)
    return RedirectResponse(
        url="/",
        status_code=303
    )