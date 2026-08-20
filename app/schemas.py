from pydantic import BaseModel, EmailStr, Field, field_validator


class ContactFormRequest(BaseModel):
    name: str = Field(..., min_length=1, max_length=150)
    email: EmailStr
    phone: str | None = Field(default=None, max_length=40)
    subject: str = Field(..., min_length=1, max_length=200)
    message: str = Field(..., min_length=1, max_length=5000)

    # Honeypot field: real users never fill this in (it's hidden on the
    # frontend). If it arrives non-empty, the submission is almost
    # certainly a bot and is silently dropped.
    website: str | None = Field(default=None, max_length=200)

    @field_validator("name", "subject", "message")
    @classmethod
    def not_blank(cls, value: str) -> str:
        stripped = value.strip()
        if not stripped:
            raise ValueError("This field cannot be blank.")
        return stripped


class ContactFormResponse(BaseModel):
    success: bool
    message: str
