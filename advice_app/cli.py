"""Command-line application that prints and speaks advice."""

from __future__ import annotations

from typing import Callable, Protocol

from .api import AdviceProvider


class Speaker(Protocol):
    """Port for speaking text aloud."""

    def speak(self, text: str) -> None:
        """Speak ``text`` aloud."""


class AdviceApp:
    """Coordinates fetching, printing and speaking advice."""

    def __init__(
        self,
        provider: AdviceProvider,
        speaker: Speaker,
        output: Callable[[str], None] = print,
    ) -> None:
        self._provider = provider
        self._speaker = speaker
        self._output = output

    def run(self) -> None:
        try:
            advice = self._provider.get_advice()
        except Exception as error:  # noqa: BLE001 - report any provider failure
            self._output(f"An error has occurred: {error}")
            return

        self._output("Advice")
        self._output(advice)

        try:
            self._speaker.speak(advice)
        except Exception as error:  # noqa: BLE001 - playback is best effort
            self._output(f"Could not play the advice aloud: {error}")
