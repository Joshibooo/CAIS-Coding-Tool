from dataclasses import dataclass
import datetime

@dataclass
class observation:
    """class for each observation"""
    timestamp: datetime.time
    primary_behaviour: list[str]
    training_states: list[str]
    recipient: str
    timing: str
    content: str
    questions_and_silence: str


