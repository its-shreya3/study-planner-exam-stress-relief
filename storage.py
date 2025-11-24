from __future__ import annotations

import json
from datetime import date
from pathlib import Path
from typing import Dict, List

from models import StudyTask

DATA_FILE: Path = Path(__file__).with_name("study_data.json")


def _task_from_dict(data: dict) -> StudyTask:
    return StudyTask(
        subject=str(data["subject"]),
        topic=str(data["topic"]),
        due_date=date.fromisoformat(str(data["due_date"])),
        duration_minutes=int(data["duration_minutes"]),
        priority=str(data["priority"]),
        is_completed=bool(data.get("is_completed", False)),
    )


def _task_to_dict(task: StudyTask) -> dict:
    return {
        "subject": task.subject,
        "topic": task.topic,
        "due_date": task.due_date.isoformat(),
        "duration_minutes": task.duration_minutes,
        "priority": task.priority,
        "is_completed": task.is_completed,
    }


def load_data() -> Dict[str, List[StudyTask]]:
    if not DATA_FILE.exists():
        return {"tasks": []}

    raw_text = DATA_FILE.read_text(encoding="utf-8")
    if not raw_text.strip():
        return {"tasks": []}

    raw = json.loads(raw_text)
    tasks = [_task_from_dict(item) for item in raw.get("tasks", [])]
    return {"tasks": tasks}


def save_data(data: Dict[str, List[StudyTask]]) -> None:
    tasks = data.get("tasks", [])
    raw = {"tasks": [_task_to_dict(task) for task in tasks]}
    DATA_FILE.write_text(json.dumps(raw, indent=2), encoding="utf-8")
