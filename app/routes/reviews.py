from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import SessionLocal
from app.models.reviews import Review
from app.ml.sentiment_model import predict_sentiment

router = APIRouter(prefix="/reviews", tags=["Reviews"])


# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/{review_id}/analyze")
def analyze_review(review_id: int, db: Session = Depends(get_db)):
    """
    Fetch review from DB -> run sentiment model -> store result
    """

    review = db.query(Review).filter(Review.id == review_id).first()

    if not review:
        raise HTTPException(status_code=404, detail="Review not found")

    # Run sentiment model
    result = predict_sentiment(review.review_text)

    # Store prediction
    review.sentiment = result["label"]
    db.commit()
    db.refresh(review)

    return {
    "review_id": review.id,
    "title": review.title,
    "review_text": review.review_text,
    "rating": review.rating,
    "predicted_sentiment": result["label"],
    "confidence": result["confidence"]
}
    rm -rf .git


