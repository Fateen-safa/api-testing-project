"""Configuration module for the API Testing Project"""

import os
from dotenv import load_dotenv


# Load environment variables
load_dotenv()


class Config:
    """Base configuration"""
    # Database - USE YOUR ACTUAL DATABASE NAME
    DB_NAME = os.getenv("DB_NAME", "testing_users_db")  # Changed from login_service to Usersdb
    DB_HOST = os.getenv("DB_HOST", "localhost")
    DB_PORT = os.getenv("DB_PORT", "5432")
    DB_USER = os.getenv("DB_USER", "postgres")
    DB_PASSWORD = os.getenv("DB_PASSWORD", "159357][")  # Your actual password
    
    @property
    def DATABASE_URL(self):
        return f"postgresql+psycopg2://{self.DB_USER}:{self.DB_PASSWORD}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"

    # Security
    SECRET_KEY = os.getenv("SECRET_KEY", "your-super-secret-and-long-random-string-here-make-it-at-least-32-characters")
    ALGORITHM = os.getenv("ALGORITHM", "HS256")
    ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))
    
    # Server
    PORT = int(os.getenv("PORT", "8000"))
    HOST = os.getenv("HOST", "127.0.0.1")


# Create a default config instance
config = Config()
DATABASE_URL = os.getenv("DATABASE_URL", config.DATABASE_URL)