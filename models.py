from __future__ import annotations
from dataclasses import dataclass
from datetime import date


@dataclass
class StudyTask:
    subject: str
    topic: str
    due_date: date
    duration_minutes: int
    priority: str
    is_completed: bool = False
