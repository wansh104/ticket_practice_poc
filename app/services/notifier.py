import logging
import httpx
from app.config import settings

logger = logging.getLogger(__name__)

async def send_webhook(event: str, payload: dict)->None:
  if settings.WEBHOOK_URL is None:
    return
  body={"event":event, **payload}
  try:
    async with httpx.AsyncClient(timeout=5.0) as client:
      response = await client.post(settings.WEBHOOK_URL, json=body)
      response.raise_for_status
  except httpx.HTTPError as exc:
    logger.warning("Webhook failed for %s: %s, event.exc")


