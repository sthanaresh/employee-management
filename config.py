from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    storage_path:str
    app_name:str

    model_config= SettingsConfigDict(
        env_file='.env',
        env_file_encoding='utf-8',
        extra='ignore'
    )

settings = Settings()
STORAGE_PATH = settings.storage_path
APP_NAME = settings.app_name