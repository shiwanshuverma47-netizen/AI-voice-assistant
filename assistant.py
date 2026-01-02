import sounddevice as sd
import soundfile as sf
import pyttsx3
from stt import transcribe

class Assistant:
    def __init__(self):
        self.sample_rate = 16000
        self.tts = pyttsx3.init()

    def say(self, text: str):
        print('TTS:', text)
        self.tts.say(text)
        self.tts.runAndWait()

    def run(self):
        print('Assistant running. Say something (recording 3 seconds)...')
        recording = sd.rec(int(3 * self.sample_rate), samplerate=self.sample_rate, channels=1, dtype='int16')
        sd.wait()
        sf.write('last.wav', recording, self.sample_rate)
        print('Saved last.wav')

        transcript = transcribe('last.wav')
        print('Transcription:', transcript)

        if transcript and not transcript.startswith('STT') and not transcript.startswith('[STT'):
            self.say('You said: ' + transcript)
        else:
            # If STT not available or failed, speak a helpful message
            self.say(transcript)

