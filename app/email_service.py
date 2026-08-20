from fastapi_mail import ConnectionConfig, FastMail, MessageSchema, MessageType

from app.config import settings
from app.schemas import ContactFormRequest

_conf = ConnectionConfig(
    MAIL_USERNAME=settings.MAIL_USERNAME,
    MAIL_PASSWORD=settings.MAIL_PASSWORD,
    MAIL_FROM=settings.MAIL_FROM or settings.MAIL_USERNAME,
    MAIL_FROM_NAME=settings.MAIL_FROM_NAME,
    MAIL_PORT=settings.MAIL_PORT,
    MAIL_SERVER=settings.MAIL_SERVER,
    MAIL_STARTTLS=settings.MAIL_STARTTLS,
    MAIL_SSL_TLS=settings.MAIL_SSL_TLS,
    USE_CREDENTIALS=True,
    VALIDATE_CERTS=True,
)


def _build_email_body(data: ContactFormRequest) -> str:
    phone_line = f"<p><strong>Phone:</strong> {data.phone}</p>" if data.phone else ""
    return f"""
    <h2>New Contact Form Submission</h2>
    <p><strong>Name:</strong> {data.name}</p>
    <p><strong>Email:</strong> {data.email}</p>
    {phone_line}
    <p><strong>Subject:</strong> {data.subject}</p>
    <p><strong>Message:</strong></p>
    <p>{data.message.replace(chr(10), "<br>")}</p>
    """


async def send_contact_email(data: ContactFormRequest) -> None:
    """
    Sends the contact form submission to the business inbox
    (settings.recipient) and CCs a confirmation-style reply-to so the team
    can reply directly to the sender by hitting "Reply".
    """
    message = MessageSchema(
        subject=f"Website Contact: {data.subject}",
        recipients=[settings.recipient],
        reply_to=[data.email],
        body=_build_email_body(data),
        subtype=MessageType.html,
    )
    fm = FastMail(_conf)
    await fm.send_message(message)
