from fastapi_mail import ConnectionConfig, FastMail
from starlette.responses import JSONResponse
from app import schemas
from app.config import settings

# Gmail

# conf = ConnectionConfig(
#     MAIL_USERNAME ="sarbeswar.cloudiumsoft@gmail.com",
#     MAIL_PASSWORD = "xtbgnxrrbkkdpwjo",
#     MAIL_FROM = "sarbeswar.cloudiumsoft@gmail.com",
#     MAIL_PORT = 465,
#     MAIL_SERVER = "smtp.gmail.com",
#     MAIL_STARTTLS = False,
#     MAIL_SSL_TLS = True,
#     USE_CREDENTIALS = True,
#     VALIDATE_CERTS = False
# )


# Brevo

conf = ConnectionConfig(
    MAIL_USERNAME=settings.mail_username,
    MAIL_PASSWORD=settings.mail_password,
    MAIL_FROM=settings.mail_from,
    MAIL_PORT=settings.mail_port,
    MAIL_SERVER=settings.mail_server,
    MAIL_STARTTLS=settings.mail_starttls,
    MAIL_SSL_TLS=settings.mail_ssl_tls,
    USE_CREDENTIALS=settings.use_credentials,
    VALIDATE_CERTS=settings.validate_certs
)

fastmail = FastMail(conf)

