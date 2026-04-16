from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

import crud
import models
from database import Base, engine, get_db
from schemas import URLCreate, URLResponse

Base.metadata.create_all(bind=engine)

app = FastAPI(title="URL Shortener API", version="1.0.0")


@app.post("/shorten", response_model=URLResponse, status_code=201)
def shorten_url(url_data: URLCreate, request: Request, db: Session = Depends(get_db)):
    original_url = str(url_data.url)
    db_url = crud.create_short_url(db, original_url)
    base_url = str(request.base_url).rstrip("/")
    short_url = f"{base_url}/{db_url.short_code}"
    return URLResponse(short_url=short_url, original_url=db_url.original_url)


@app.get("/{short_code}")
def redirect_to_url(short_code: str, db: Session = Depends(get_db)):
    db_url = crud.get_url_by_short_code(db, short_code)
    if not db_url:
        raise HTTPException(status_code=404, detail="Short URL not found")
    return RedirectResponse(url=db_url.original_url, status_code=301)
