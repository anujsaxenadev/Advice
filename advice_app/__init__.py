"""Advice application package."""

from .api import AdviceApiClient, AdviceProvider
from .cli import AdviceApp
from .speech import GttsSpeaker, SpeechSynthesizer, SystemAudioPlayer

__all__ = [
    "AdviceApiClient",
    "AdviceApp",
    "AdviceProvider",
    "GttsSpeaker",
    "SpeechSynthesizer",
    "SystemAudioPlayer",
]
