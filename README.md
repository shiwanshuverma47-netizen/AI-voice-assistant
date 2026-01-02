# AI Voice Assistant (MVP)

This repository contains an AI voice assistant MVP.

## Goals
- Hotword detection, speech-to-text (local), intent handling, and speech responses.
- Cross-platform but starting with Windows desktop.

## How to run locally
1. Create a Python virtual environment: python -m venv .venv
2. Activate it: .\.venv\Scripts\activate
3. Install requirements: pip install -r requirements.txt
4. Run audio test: python audio_test.py

## Development
- We will use open-source STT (Whisper or Vosk), `sounddevice` for I/O, and `pyttsx3` or Coqui for TTS.

## License
MIT
