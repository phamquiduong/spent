import logging
from typing import Any

import httpx
from celery import shared_task

_logger = logging.getLogger(__name__)


@shared_task
def call_post(url: str, json: dict[str, Any]) -> None:
    try:
        response = httpx.post(url, json=json)
        response.raise_for_status()
    except httpx.HTTPError:
        _logger.exception("Call API error")
