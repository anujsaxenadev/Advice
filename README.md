# Advice

**Open the web page: [https://anujsaxenadev.github.io/Advice/](https://anujsaxenadev.github.io/Advice/)**

A simple Python program that gives useful advice on every run. It uses the [adviceslip](https://adviceslip.com/) API to get the advice, prints it, and speaks it aloud with [gTTS](https://gtts.readthedocs.io/).

![Advice](https://raw.githubusercontent.com/anujsaxenadev/Advice/master/advice.png "Advice")

## Web page

Open `index.html` (or the GitHub Pages site) and click the packet. It unwraps with a smooth animation and shows a piece of advice. You can get new advice, listen to it, or wrap it again.

## Python program

```bash
pip install -r requirements.txt
python advice.py
```

The program uses `afplay` on macOS, `ffplay` on Windows, and the first available player from `mpv`, `mplayer`, `ffplay`, `aplay` on Linux.

## Project layout

- `advice.py` — entry point
- `advice_app/api.py` — advice source (`AdviceProvider`, `AdviceApiClient`)
- `advice_app/speech.py` — text-to-speech and playback (`SpeechSynthesizer`, `AudioPlayer`, `AdviceSpeaker`)
- `advice_app/cli.py` — application flow (`AdviceApp`)
- `index.html` — interactive web page
