from pydantic_settings import BaseSettings, SettingsConfigDict

class Config(BaseSettings):
    app_name: str = "Practice Backend"
    debug: bool = True

    database_url: str # reads DATABASE_URL

    secret_key: str # reads SECRET_KEY

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore" # tells it to ignore additional environment variables not defined in the model.
    )
    
app_config = Config()