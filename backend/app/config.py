from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    All environment-driven config lives here, in one place.
    Every other module imports `settings` instead of calling os.getenv()
    directly - keeps secrets and config out of business logic.
    """

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    gemini_api_key: str = ""
    environment: str = "development"
    database_url: str = "sqlite:///./adversary_platform.db"


settings = Settings()
