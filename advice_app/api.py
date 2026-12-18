"""Fetch advice from the Advice Slip API."""

from __future__ import annotations

from typing import Protocol

import requests

ADVICE_URL = "https://api.adviceslip.com/advice"


class AdviceProvider(Protocol):
    """Port for any source of advice."""

    def get_advice(self) -> str:
        """Return one piece of advice."""


class AdviceApiClient:
    """AdviceProvider backed by the Advice Slip HTTP API."""

    def __init__(
        self,
        url: str = ADVICE_URL,
        session: requests.Session | None = None,
        timeout: float = 10.0,
    ) -> None:
        self._url = url
        self._session = session or requests.Session()
        self._timeout = timeout

    def get_advice(self) -> str:
        response = self._session.get(self._url, timeout=self._timeout)
        response.raise_for_status()
        payload = response.json()
        advice = payload.get("slip", {}).get("advice")
        if not isinstance(advice, str) or not advice.strip():
            raise ValueError("The API returned no advice.")
        return advice.strip()
