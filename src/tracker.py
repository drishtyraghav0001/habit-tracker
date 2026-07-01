"""Core habit tracking models and streak calculations."""

from dataclasses import dataclass, field
from datetime import date


@dataclass
class Habit:
    name: str
    category: str = "general"
    target_per_week: int = 7
    completed_dates: list[str] = field(default_factory=list)
    archived: bool = False
