from fastapi import FastAPI
from typing import List
from pydantic import BaseModel
import os

app = FastAPI(title="Restaurant API", version="0.1.0")


class Restaurant(BaseModel):
    id: int
    name: str
    cuisine: str
    rating: float


# Sample restaurant data
restaurants = [
    Restaurant(id=1, name="The Gourmet Kitchen", cuisine="Italian", rating=4.5),
    Restaurant(id=2, name="Sushi Paradise", cuisine="Japanese", rating=4.8),
    Restaurant(id=3, name="BBQ Express", cuisine="American", rating=4.2),
    Restaurant(id=4, name="Spice Route", cuisine="Indian", rating=4.7),
    Restaurant(id=5, name="Le Bistro", cuisine="French", rating=4.6),
]


@app.get("/health")
async def health():
    """Health check endpoint"""
    return {"status": "healthy"}


@app.get("/restaurants", response_model=List[Restaurant])
async def get_restaurants():
    """Get all restaurants"""
    return restaurants


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=int(os.getenv("PORT", 8000)))
