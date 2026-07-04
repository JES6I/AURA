from brain.llm import LocalLLM
from brain.conversation import Message
from voice.tts import TextToSpeech
from skills.manager import SkillManager

llm = LocalLLM()
tts = TextToSpeech()
skills = SkillManager()

conversation = []

print("=== AURA v0.2 ===")
tts.speak("Hello, I am AURA. How can I help you?")
print("Type 'exit' to quit.\n")

while True:

    user = input("You: ")

    if user.lower() == "exit":
        tts.speak("Goodbye!")
        break

    conversation.append(
        Message(
            role="user",
            content=user
        )
    )

    result = llm.chat(conversation)

    action = result.get("action", "none")
    response = result.get("response", "")

    print(type(result))
    print(result)

    if action == "open_app":

        parameters = result.get("parameters", {})

        response = skills.execute(
            "open_app",
            parameters
        )

    print("AURA:", response)

    tts.speak(response)

    conversation.append(
        Message(
            role="assistant",
            content=response
        )
    )