from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    NASA_API_BASE_URL: str = "https://epic.gsfc.nasa.gov/api"
    NASA_ARCHIVE_URL: str = "https://epic.gsfc.nasa.gov/archive"
    
    class Config:
        env_file = ".env"

settings = Settings()