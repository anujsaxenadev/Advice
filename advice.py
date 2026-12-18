"""Entry point: print and speak one piece of advice."""

from __future__ import annotations

from advice_app import (
    AdviceApiClient,
    AdviceApp,
    GttsSpeaker,
    SystemAudioPlayer,
)
from advice_app.speech import AdviceSpeaker


def main() -> None:
    app = AdviceApp(
        provider=AdviceApiClient(),
        speaker=AdviceSpeaker(GttsSpeaker(), SystemAudioPlayer()),
    )
    app.run()


if __name__ == "__main__":
    main()
