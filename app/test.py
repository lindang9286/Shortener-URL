# from .db import engine

# def test_connection():
#     try:
#         with engine.connect() as connection:
#             print("✅ Database connection successful")
#     except Exception as e:
#         print("❌ Database connection failed")
#         print(e)

# if __name__ == "__main__":
#     test_connection()



import os
from dotenv import load_dotenv
def check_env():
    load_dotenv()
    print(os.getenv("SHORTENER_SECRET_OFFSET"))

if __name__ == "__main__":
    check_env()