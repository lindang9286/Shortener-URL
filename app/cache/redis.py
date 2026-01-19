import redis
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()
REDIS_HOST = os.getenv("REDIS_HOST")

# Create a Redis client
redis_client = redis.StrictRedis(host=REDIS_HOST, port=6379, db=0, decode_responses=True)

URL_CACHE_PREFIX = "url_cache:"
URL_CACHE_TTL = 600 

def get(key: str):
    try:
        return redis_client.get(f"{URL_CACHE_PREFIX}{key}")
    except Exception as e:
        return None

def set(key: str, value: str):
    try:
        redis_client.set(f"{URL_CACHE_PREFIX}{key}", value, ex=URL_CACHE_TTL)
    except Exception as e:
        pass
