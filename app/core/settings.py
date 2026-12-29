from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str
    app_version: str
    llm_model: str
    llm_embedding_model: str
    llm_base_url: str
    llm_api_key: str | None

    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()