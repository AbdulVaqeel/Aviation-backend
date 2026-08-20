# Aviation Co. — Backend (FastAPI)

Minimal FastAPI backend for the Aviation Co. website. It serves exactly one
functional endpoint, `POST /api/contact`, which validates a contact form
submission and emails it to the business inbox. No database.

## Setup

```bash
python3 -m venv venv
source venv/bin/activate      # on Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env          # then fill in your real SMTP credentials
```

## Run (development)

```bash
uvicorn app.main:app --reload --port 8000
```

The API will be at http://localhost:8000. Interactive docs at
http://localhost:8000/docs.

## Run (production)

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 2
```

Put this behind a reverse proxy (nginx, Caddy, etc.) with HTTPS in front of it.

## Endpoint

### `POST /api/contact`

Request body:

```json
{
  "name": "Jane Doe",
  "email": "jane@example.com",
  "phone": "+966501234567",
  "subject": "Charter inquiry",
  "message": "I'd like to ask about..."
}
```

`phone` is optional. All other fields are required.

Response (success):

```json
{ "success": true, "message": "Message sent successfully." }
```

On validation errors, FastAPI returns `422` with details. On email delivery
failure, it returns `502`. Repeated submissions from the same IP within
`RATE_LIMIT_SECONDS` (default 30s) get a `429`.

## Email delivery

Uses `fastapi-mail` over SMTP. Configure `MAIL_*` variables in `.env`.
Works with Gmail (App Password), Outlook/Microsoft 365, SendGrid's SMTP
relay, Amazon SES SMTP, or any standard SMTP provider. The email's
`Reply-To` is set to the submitter's address, so the team can just hit
"Reply" in their inbox.

## Connecting the frontend

In the frontend project, set `VITE_API_BASE_URL` (see its `.env.example`)
to wherever this backend is deployed, e.g. `https://api.aviationco.sa`.
Make sure that same frontend origin is listed in `ALLOWED_ORIGINS` here.

## Spam protection

- **Honeypot field** (`website`): the frontend should include a hidden
  input named `website` that real users never see or fill in. If it
  arrives non-empty, the backend silently drops the submission without
  sending an email, while still returning a success response (so bots
  don't learn anything from the response).
- **Basic rate limiting**: one submission per IP per `RATE_LIMIT_SECONDS`.
  In-memory, per-process — fine for a single instance; swap for a
  Redis-backed limiter if you scale to multiple workers/instances.
