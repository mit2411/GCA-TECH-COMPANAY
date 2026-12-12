from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "GCA — Autonomous AI Cybersecurity & Bug Hunting Platform"
    VERSION: str = "2.6.0"
    GCA_ENV: str = "production"
    GCA_SECRET_KEY: str = "gca-enterprise-secret-key-2026"
    LLM_API_KEY: str = ""
    MAX_CONCURRENT_SCANS: int = 5

    class Config:
        env_file = ".env"

settings = Settings()
