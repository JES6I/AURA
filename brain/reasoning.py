import re


class ReasoningEngine:

    def __init__(self):

        self.intents = {

            "weather": [
                "weather",
                "temperature",
                "rain",
                "forecast"
            ],

            "math": [
                "calculate",
                "plus",
                "minus",
                "multiply",
                "divide"
            ],

            "search": [
                "search",
                "find",
                "look up",
                "google"
            ],

            "system": [
                "shutdown",
                "restart",
                "open",
                "close"
            ]

        }

    def analyze(self, text):

        text = text.lower()

        for intent, words in self.intents.items():

            for word in words:

                if word in text:

                    return {
                        "intent": intent,
                        "confidence": 0.95,
                        "requires_skill": True
                    }

        if re.search(r"\d+\s*[\+\-\*/]\s*\d+", text):

            return {
                "intent": "math",
                "confidence": 1.0,
                "requires_skill": True
            }

        return {
            "intent": "conversation",
            "confidence": 0.80,
            "requires_skill": False
        }