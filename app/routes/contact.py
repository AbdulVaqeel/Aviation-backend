import logging

from fastapi import APIRouter, HTTPException, Request, status

from app.email_service import send_contact_email
from app.rate_limit import is_rate_limited
from app.schemas import ContactFormRequest, ContactFormResponse

logger = logging.getLogger("aviation.contact")

router = APIRouter(prefix="/api", tags=["contact"])


@router.post("/contact", response_model=ContactFormResponse)
async def submit_contact_form(payload: ContactFormRequest, request: Request):
    # Honeypot: bots fill every field, including hidden ones. Silently
    # report success without sending anything.
    if payload.website:
        logger.info("Honeypot triggered, dropping submission silently.")
        return ContactFormResponse(success=True, message="Message sent.")

    client_ip = request.client.host if request.client else "unknown"
    if is_rate_limited(client_ip):
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="Please wait a moment before submitting again.",
        )

    try:
        await send_contact_email(payload)
    except Exception:
        logger.exception("Failed to send contact form email.")
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Could not send your message right now. Please try again shortly.",
        )

    return ContactFormResponse(success=True, message="Message sent successfully.")
