from dataclasses import dataclass, field
from datetime import datetime

@dataclass
class BrainState:
    status: str = "idle"
    current_goal: str | None = None
    current_task: str | None = None
    focus: str = "general"

    started_at: datetime = field(default_factory=datetime.now)

    thinking: bool = False

    last_input: str = ""
    last_response: str = ""