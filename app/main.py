from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.routes.contact import router as contact_router

app = FastAPI(
    title="Aviation Co. API",
    description="Backend for the Aviation Co. website. Currently serves a single "
    "endpoint: POST /api/contact, which emails contact form submissions "
    "to the business inbox.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins_list,
    allow_credentials=True,
    allow_methods=["POST", "GET"],
    allow_headers=["*"],
)

app.include_router(contact_router)


@app.get("/", tags=["health"])
async def root():
    return {"status": "ok", "service": "aviation-co-api"}


@app.get("/health", tags=["health"])
async def health():
    return {"status": "healthy"}
