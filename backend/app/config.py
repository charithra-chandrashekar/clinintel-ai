from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    ollama_model: str = "qwen3:4b"
    ollama_host: str = "http://localhost:11434"
    clinicaltrials_api: str = "https://clinicaltrials.gov/api/v2/studies"
    max_results: int = 10

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
