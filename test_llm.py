from brain.llm import LocalLLM
from brain.conversation import Message

llm = LocalLLM()

messages = [
    Message("user", "Hello, my name is Adhii.")
]

reply = llm.chat(messages)

print(reply)