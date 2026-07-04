import subprocess
import tempfile
import os
import winsound


class TextToSpeech:
    def __init__(self):
        self.piper = r"C:\Users\afnan\Downloads\piper_windows_amd64\piper\piper.exe"

        self.voice = r"C:\Users\afnan\Downloads\piper_windows_amd64\piper\en_US-lessac-medium.onnx"

    def speak(self, text):

        wav = tempfile.NamedTemporaryFile(
            suffix=".wav",
            delete=False
        ).name

        subprocess.run(
            [
                self.piper,
                "--model",
                self.voice,
                "--output_file",
                wav,
            ],
            input=text,
            text=True,
            capture_output=True,
        )

        winsound.PlaySound(wav, winsound.SND_FILENAME)

        os.remove(wav)