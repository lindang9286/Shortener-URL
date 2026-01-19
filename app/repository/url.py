from ..db.session import SessionLocal
from ..models.urls import URL

def get_url(code, db):
    try:
        return db.query(URL).filter_by(code=code).first()
    except Exception: # can logging later
        raise

def create_url(long_url, code, db):
    try:
        url = URL(
            long_url=long_url,
            code=code,
        )
        db.add(url)
        db.flush()
        return url
    except Exception: # can logging later
        db.rollback()
        raise
