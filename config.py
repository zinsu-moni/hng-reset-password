from pydantic import BaseSettings, AnyHttpUrl


class Settings(BaseSettings):
    # Async SQLAlchemy URL, e.g. postgresql+asyncpg://user:pass@localhost:5432/dbname
    database_url: str

    # SendGrid
    sendgrid_api_key: str
    sendgrid_from_email: str = "noreply@example.com"

    # Frontend URL used in reset links
    frontend_url: AnyHttpUrl = "https://myfrontend.com"

    # Token expiry minutes
    token_expiry_minutes: int = 30

    class Config:
        env_file = ".env"


settings = Settings()
