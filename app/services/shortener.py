from hashids import Hashids
import os
from dotenv import load_dotenv
import secrets
import string

from app.db.session import SessionLocal
from sqlalchemy.orm import Session
from app.cache.redis import get, set
from app.repository.url import get_url, create_url
from app.models.urls import URL
from sqlalchemy import update

CLICK_COUNT_PREFIX = "click_count:"

def generate_code(length: int = 7) -> str:
    ALPHABET = string.ascii_letters + string.digits  # a-zA-Z0-9 (62)
    return ''.join(secrets.choice(ALPHABET) for _ in range(length))

def encode_id(id: int) -> str:
    load_dotenv()
    hashids = Hashids(
    salt=os.getenv("SHORTENER_SECRET_OFFSET"),
    min_length=8
    )
    return hashids.encode(id)

def shorten_url(long_url: str, db: Session):
    code = generate_code()
    url = create_url(long_url=long_url, code=code, db=db)
    url.code = encode_id(url.id)
    try:
        db.commit()
    except Exception as e:
        db.rollback()
        raise
    db.refresh(url)
    return url

def increase_click_count(code: str, redis_client):
    redis_client.incr(f"{CLICK_COUNT_PREFIX}{code}")

def flush_click_count(db: Session, redis_client):
    keys = redis_client.scan_iter(f"{CLICK_COUNT_PREFIX}*")
    for key in keys:
        code = key.replace(CLICK_COUNT_PREFIX, "")
        count = redis_client.getdel(key)
        if not count:
            continue
        db.execute(
            update(URL)
            .where(URL.code == code)
            .values(click_count=URL.click_count + int(count))
        )

    try:
        db.commit()
    except Exception as e:
        db.rollback()
        raise


def get_long_url_from_code(code, db, redis_client):
    cached_url = get(code)
    if cached_url:
        print("---------CACHE HIT-----------")
        increase_click_count(code, redis_client)
        return cached_url
    url = get_url(code, db)
    print("----------DB HIT-----------------")
    if url is None:
        return None
    set(code, url.long_url)
    url.click_count += 1
    try:
        db.commit()
    except Exception as e:
        db.rollback()
        raise
    return url.long_url
    

