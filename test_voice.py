from voice.listen import SpeechRecognizer

mic = SpeechRecognizer()

while True:

    text = mic.listen()

    print("You:", text)