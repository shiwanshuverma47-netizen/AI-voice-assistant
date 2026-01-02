def transcribe(audio_path: str) -> str:
    """Transcribe audio_path using Whisper if available.

    Falls back to a helpful message if Whisper is not installed.
    """
    try:
        import whisper
    except Exception as e:
        return ("STT not available: Whisper not installed. "
                "Install with `pip install -U openai-whisper` and ffmpeg.")

    try:
        model = whisper.load_model("tiny")
        result = model.transcribe(audio_path)
        text = result.get('text', '').strip()
        return text if text else '[No speech detected]'
    except Exception as e:
        return f'[STT failed: {e}]'
