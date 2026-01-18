from pydantic import BaseModel, HttpUrl

class ShortenRequest(BaseModel):
    long_url: HttpUrl

class ShortenResponse(BaseModel):
    code: str

class URLResponse(BaseModel):
    id: int
    code: str
    long_url: str
    created_at: str
    click_count: int