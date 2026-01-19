from fastapi import FastAPI, Depends, HTTPException
from fastapi.responses import RedirectResponse
from .db.session import SessionLocal
from sqlalchemy.orm import Session
from .schemas.url import ShortenRequest
from .services.shortener import shorten_url, get_long_url_from_code
from .cache.redis import redis_client

app = FastAPI(title="URL Shortener")

@app.get("/")
def health():
    return {"API health status": "ok"}

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# API Endpoint to Write (POST)
@app.post("/v1/urls")
def  shortener_url(long_url_input: ShortenRequest, db: Session = Depends(get_db)):
    url = shorten_url(str(long_url_input.long_url), db)
    return {
        "message": "URL created",
        "id": url.id,
        "code": url.code
    }


# API Endpoint to Read (GET)
@app.get("/v1/urls/{code}")
def read_url(code: str, db: Session = Depends(get_db)):
    long_url = get_long_url_from_code(code, db, redis_client)
    if long_url is None:
        raise HTTPException(status_code=404, detail="URL not found")
    return RedirectResponse(
            url=long_url,
            status_code=307
        )




