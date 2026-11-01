import secrets
from fastapi import Security
from fastapi.security import APIKeyHeader
from app.config import settings
from app.exceptions import InvalidAPIKey

api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)

def require_api_key(key: str | None=Security(api_key_header)):
  if key is None or not secrets.compare_digest(key,settings.API_KEY):
    raise InvalidAPIKey
