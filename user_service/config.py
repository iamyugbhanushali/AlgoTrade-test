from pydantic_settings import BaseSettings
import os

class Settings(BaseSettings):
    database_url: str = "sqlite+aiosqlite:///./algo_playground.db"
    jwt_secret: str = "4f2e3a57d1b4c6a8f7e9d0a123456789abcdef1234567890fedcba0987654321"
    access_token_expire_minutes: int = 1440

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        env_ignore_empty = True

# Create settings with defaults, ignore .env file if it has issues
try:
    settings = Settings()
except Exception as e:
    print(f"Warning: Could not load .env file: {e}")
    print("Using default settings...")
    settings = Settings(_env_file=None)
