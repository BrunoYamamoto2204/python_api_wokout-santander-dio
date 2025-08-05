from dataclasses import Field
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DB_URL: str = 'postgresql+asyncpg://workout:workout@localhost:59851/workout'

settings = Settings()