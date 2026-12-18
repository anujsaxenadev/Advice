"""Text-to-speech and audio playback."""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Protocol

from gtts import gTTS


class SpeechSynthesizer(Protocol):
    """Port for turning text into an audio file."""

    def synthesize(self, text: str, destination: Path) -> None:
        """Write speech for ``text`` to ``destination``."""


class AudioPlayer(Protocol):
    """Port for playing an audio file."""

    def play(self, path: Path) -> None:
        """Play the audio file at ``path``."""


class GttsSpeaker:
    """SpeechSynthesizer backed by Google Text-to-Speech."""

    def __init__(self, language: str = "en", slow: bool = False) -> None:
        self._language = language
        self._slow = slow

    def synthesize(self, text: str, destination: Path) -> None:
        gTTS(text=text, lang=self._language, slow=self._slow).save(str(destination))


class SystemAudioPlayer:
    """AudioPlayer that uses the first available system media player."""

    def __init__(self, candidates: list[str] | None = None) -> None:
        self._candidates = candidates or self._default_candidates()

    @staticmethod
    def _default_candidates() -> list[str]:
        if sys.platform == "darwin":
            return ["afplay"]
        if sys.platform.startswith("win"):
            return ["ffplay"]
        return ["mpv", "mplayer", "ffplay", "aplay"]

    def play(self, path: Path) -> None:
        for name in self._candidates:
            executable = shutil.which(name)
            if executable is None:
                continue
            command = [executable, str(path)]
            if name == "ffplay":
                command = [executable, "-nodisp", "-autoexit", "-loglevel", "quiet", str(path)]
            subprocess.run(command, check=True)
            return
        raise RuntimeError(
            "No audio player found. Install one of: " + ", ".join(self._candidates)
        )


class AdviceSpeaker:
    """Plays advice aloud by combining a synthesizer and a player."""

    def __init__(self, synthesizer: SpeechSynthesizer, player: AudioPlayer) -> None:
        self._synthesizer = synthesizer
        self._player = player

    def speak(self, text: str) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            audio_path = Path(tmp_dir) / "voice.mp3"
            self._synthesizer.synthesize(text, audio_path)
            self._player.play(audio_path)
