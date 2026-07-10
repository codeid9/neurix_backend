from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "Neurix API"
    VERSION: str = "1.0.0"

    FRONTEND_URL: str = "http://localhost:5173"

    SECRET_KEY: str = "change_this_secret"

    ALGORITHM: str = "HS256"

    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60


    class Config:
        env_file = ".env"


settings = Settings()