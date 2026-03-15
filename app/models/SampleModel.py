from sqlalchemy import Column, Integer, String, DateTime, func
from config.postgreDb import Base


class SampleModel(Base):
    """
    Sample SQLAlchemy model. 
    Replace or extend this with your own models.
    """
    __tablename__ = "samples"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(255), nullable=False)
    description = Column(String(500), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())