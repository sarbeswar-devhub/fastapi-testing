from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_hostname: str
    database_name: str
    database_username: str
    database_password: str
    database_port: str
    secret_key: str
    algorithm: str
    access_token_expire_minutes: int
    mail_username: str
    mail_password: str
    mail_from: str
    mail_port: int
    mail_server: str
    mail_starttls: bool
    mail_ssl_tls: bool
    use_credentials: bool
    validate_certs: bool

    class Config:
        env_file = '.env'


settings = Settings()