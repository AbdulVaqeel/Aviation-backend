from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    App configuration, loaded from environment variables (or a .env file
    in local development). See .env.example for the full list.
    """

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    # --- General ---
    ENVIRONMENT: str = "development"

    # --- CORS ---
    # Comma-separated list of allowed frontend origins, e.g.
    # "https://aviationco.sa,https://www.aviationco.sa"
    ALLOWED_ORIGINS: str = "http://localhost:5173"

    # --- SMTP / outgoing email ---
    MAIL_USERNAME: str = ""
    MAIL_PASSWORD: str = ""
    MAIL_FROM: str = ""
    MAIL_FROM_NAME: str = "Aviation Co. Website"
    MAIL_SERVER: str = "smtp.gmail.com"
    MAIL_PORT: int = 587
    MAIL_STARTTLS: bool = True
    MAIL_SSL_TLS: bool = False

    # Business inbox that should receive contact form submissions.
    # Defaults to MAIL_USERNAME if not set separately.
    CONTACT_RECIPIENT_EMAIL: str = ""

    # --- Basic anti-spam ---
    # Minimum seconds between two submissions from the same IP address.
    RATE_LIMIT_SECONDS: int = 30

    @property
    def allowed_origins_list(self) -> list[str]:
        return [origin.strip() for origin in self.ALLOWED_ORIGINS.split(",") if origin.strip()]

    @property
    def recipient(self) -> str:
        return self.CONTACT_RECIPIENT_EMAIL or self.MAIL_USERNAME


settings = Settings()
