from pydantic_settings import BaseSettings
from typing import Optional
from urllib.parse import quote_plus


class Settings(BaseSettings):
    # Database Settings
    DB_NAME: str
    DB_PORT: int
    DB_USER: str
    DB_HOST: str
    DB_PASSWORD: str

    # Client/Frontend URL
    CLIENT_URL: str = "http://localhost:5173"

    # JWT Configuration
    JWT_SECRET: str
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 43200

    # Server Configuration
    PORT: int = 5000

    # Cloudinary Configuration (optional - uncomment when needed)
    # CLOUDINARY_CLOUD_NAME: Optional[str] = None
    # CLOUDINARY_API_KEY: Optional[str] = None
    # CLOUDINARY_API_SECRET: Optional[str] = None

    @property
    def DATABASE_URL(self) -> str:
        """Build PostgreSQL database URL with URL-encoded password"""
        password = quote_plus(self.DB_PASSWORD)
        return f"postgresql+psycopg2://{self.DB_USER}:{password}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True


settings = Settings()
