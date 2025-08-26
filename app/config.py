from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    app_name: str = Field(default="Movie API", alias="APP_NAME")
    app_env: str = Field(default="local", alias="APP_ENV")
    app_debug: bool = Field(default=True, alias="APP_DEBUG")
    port: int = Field(default=8000, alias="PORT")

    database_url: str = Field(default="sqlite:///./movies.db", alias="DATABASE_URL")

    default_page: int = Field(default=1, alias="DEFAULT_PAGE")
    default_limit: int = Field(default=10, alias="DEFAULT_LIMIT")
    max_limit: int = Field(default=100, alias="MAX_LIMIT")

    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
        "extra": "ignore"
    }

settings = Settings()
