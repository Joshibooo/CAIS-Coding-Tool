from dataclasses import dataclass, field
from datetime import time

@dataclass
class Observation:
    timestamp: time = time(0, 0, 0)
    primary_behaviour: list[str] = field(default_factory=list)
    training_states: list[str] = field(default_factory=list)
    phase_of_play: list[str] = field(default_factory=list)
    recipient: str | None = None
    timing: str | None = None
    content: str | None = None
    questions_and_silence: str | None = None

    def __post_init__(self):
        if not self.primary_behaviour:
            raise ValueError("primary_behaviour must contain at least one item.")


