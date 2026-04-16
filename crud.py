import random
import string
from sqlalchemy.orm import Session
from models import URL


def generate_short_code(length: int = 6) -> str:
    characters = string.ascii_letters + string.digits
    return "".join(random.choices(characters, k=length))


def get_url_by_short_code(db: Session, short_code: str) -> URL | None:
    return db.query(URL).filter(URL.short_code == short_code).first()


def get_url_by_original(db: Session, original_url: str) -> URL | None:
    return db.query(URL).filter(URL.original_url == original_url).first()


def create_short_url(db: Session, original_url: str) -> URL:
    existing = get_url_by_original(db, original_url)
    if existing:
        return existing

    while True:
        short_code = generate_short_code()
        if not get_url_by_short_code(db, short_code):
            break

    db_url = URL(original_url=original_url, short_code=short_code)
    db.add(db_url)
    db.commit()
    db.refresh(db_url)
    return db_url
