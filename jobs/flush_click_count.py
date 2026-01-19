from app.services.shortener import flush_click_count
from app.db.session import SessionLocal
from app.cache.redis import redis_client


def main():
    db = SessionLocal()
    try:
        flush_click_count(db, redis_client)
        print("Click counts flushed successfully.")
    except Exception as e:
        print(f"Error flushing click counts: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    main()