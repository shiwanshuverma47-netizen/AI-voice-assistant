import sounddevice as sd
import soundfile as sf
import numpy as np

DURATION = 5  # seconds
SAMPLE_RATE = 16000
FILENAME = 'test_recording.wav'

print('Recording for {} seconds...'.format(DURATION))
recording = sd.rec(int(DURATION * SAMPLE_RATE), samplerate=SAMPLE_RATE, channels=1, dtype='int16')
sd.wait()
print('Recording complete, saving to', FILENAME)
sf.write(FILENAME, recording, SAMPLE_RATE)

print('Playing back...')
data, fs = sf.read(FILENAME, dtype='int16')
sd.play(data, fs)
sd.wait()
print('Done.')
