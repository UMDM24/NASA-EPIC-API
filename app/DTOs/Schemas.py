from pydantic import BaseModel
from typing import List, Optional

class ImageDetail(BaseModel):
    image: str
    date: str
    caption: str
    image_url: str
    centroid_lat: float
    centroid_lon: float

class WelcomeMessage(BaseModel):
    message: str
    version: str