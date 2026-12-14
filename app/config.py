from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings): 

    DATABASE_URL : str 
    GOGGLE_GEMINI_API_KEY : str

    model_config = SettingsConfigDict(
        env_file = ".env"
    )

settings = Settings()


