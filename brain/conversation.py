from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Message:
    role: str
    content: str
    timestamp: datetime = field(default_factory=datetime.now)


class ConversationManager:

    def __init__(self):
        self.history = []
        self.current_topic = None
        self.awaiting_response = False
        self.pending_question = None

    def add_user(self, text):
        self.history.append(Message("user", text))

    def add_assistant(self, text):
        self.history.append(Message("assistant", text))

    def last_messages(self, limit=10):
        return self.history[-limit:]

    def clear(self):
        self.history.clear()
        self.current_topic = None
        self.awaiting_response = False
        self.pending_question = None