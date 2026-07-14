from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # ==========================
    # Application
    # ==========================
    app_name: str
    app_version: str
    app_env: str
    debug: bool

    # ==========================
    # Server
    # ==========================
    host: str
    port: int

    # ==========================
    # Database
    # ==========================
    database_url: str

   
    # ==========================
    # LLM Configuration
    # ==========================
    llm_provider: str = "groq"
    groq_api_key: str
    llm_model: str = "openai/gpt-oss-20b"

    # ==========================
    # Sarvam AI
    # ==========================
    sarvam_api_key: str

    system_user_id: str


    # ==========================
    # WhatsApp
    # ==========================
    whatsapp_access_token: str
    whatsapp_phone_number_id: str   
    whatsapp_verify_token: str
    whatsapp_api_version: str 
    # ==========================
    # Security
    # ==========================
    secret_key: str
    algorithm: str
    access_token_expire_minutes: int

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )




settings = Settings()