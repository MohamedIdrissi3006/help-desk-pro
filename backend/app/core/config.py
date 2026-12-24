from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file="../.env",extra="ignore")
    app_env: str = "dev"
    database_url: str 
    secret_key: str
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 60
    first_admin_email: str | None = None
    first_admin_password: str | None = None

settings = Settings()