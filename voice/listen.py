import queue
import json
import sounddevice as sd
from vosk import Model, KaldiRecognizer


class SpeechRecognizer:
    def __init__(self):
        print("Loading Vosk model...")

        self.model = Model(
            r"C:\Users\afnan\Downloads\vosk-model-small-en-us-0.15\vosk-model-small-en-us-0.15"
        )

        self.q = queue.Queue()

        print("✅ Vosk Ready!")

    def callback(self, indata, frames, time, status):
        if status:
            print(status)
        self.q.put(bytes(indata))

    def listen(self):
        recognizer = KaldiRecognizer(self.model, 16000)

        print("🎤 Listening...")

        with sd.RawInputStream(
            samplerate=16000,
            blocksize=8000,
            dtype="int16",
            channels=1,
            callback=self.callback,
        ):
            while True:
                data = self.q.get()

                if recognizer.AcceptWaveform(data):
                    result = json.loads(recognizer.Result())
                    text = result.get("text", "").strip()

                    if text:
                        return text