import os
from typing import List
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # API Keys
    openweather_api_key: str
    google_elevation_key: str
    kakao_api_key: str
    
    # Database
    supabase_url: str = ""
    supabase_key: str = ""
    
    # Server Configuration
    host: str = "0.0.0.0"
    port: int = 8000
    debug: bool = True
    
    # CORS Settings
    allowed_origins: List[str] = [
        "http://localhost:3000",
        "http://localhost:5173",
        "https://your-amplify-domain.com"
    ]
    
    # Cache Settings
    redis_url: str = "redis://localhost:6379"
    cache_ttl: int = 3600
    
    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()

