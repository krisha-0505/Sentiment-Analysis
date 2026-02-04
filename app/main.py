from fastapi import FastAPI

from app.routes.reviews import router as reviews_router

app = FastAPI(title="Sentiment Analysis API")

# Register routes
app.include_router(reviews_router)


@app.get("/")
def health_check():
    return {"status": "API is running"}
