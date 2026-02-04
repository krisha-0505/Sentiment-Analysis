  
from sqlalchemy import Column, Integer, String, Text, Float, DateTime
from app.db.base import Base
from sqlalchemy.sql import func

class Review(Base):
    __tablename__ = "reviews"
    __table_args__ = {
        "comment": "Stores Amazon product reviews for sentiment analysis"
    }

    id = Column(Integer, primary_key=True, index=True)
    
    title = Column(Text, nullable=False)
    # Review text from dataset
    review_text = Column(Text, nullable=False)
    # Optional fields (based on typical Amazon datasets)
    rating = Column(Float, nullable=True)
    
    target = Column(Integer, nullable=False, comment="Sentiment Label")

    created_at = Column(DateTime, server_default=func.now())
    # Sentiment output (filled later by model)
    sentiment = Column(String(20), index=True)
