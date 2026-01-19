from ..db.base import Base
from sqlalchemy import Column, Integer, String, TIMESTAMP, func


class URL(Base):
    __tablename__ = "urls"
    id = Column(Integer, primary_key=True)
    long_url = Column(String, nullable=False)
    code = Column(String, unique=True, nullable=False)
    created_at = Column(TIMESTAMP, server_default=func.now())
    click_count = Column(Integer, default=0)

