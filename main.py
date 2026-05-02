import queue
import sounddevice as sd
import json
from vosk import Model, KaldiRecognizer
import pyttsx3

engine = pyttsx3.init()
engine.setProperty('rate',170)

def speak(text):
    engine.say(text)
    engine.runAndWait()


q = queue.Queue()

def callback(indata, frames, time, status):
    q.put(bytes(indata))

model = Model("vosk-model-en-in-0.5")  # download vosk model
rec = KaldiRecognizer(model, 16000)

with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16',
                       channels=1, callback=callback):
    print("Listening...")
    while True:
        data = q.get()
        if rec.AcceptWaveform(data):
            result = json.loads(rec.Result())
            speak(result['text'])