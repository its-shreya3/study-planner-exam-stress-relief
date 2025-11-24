from __future__ import annotations

from datetime import date
from typing import List

from models import StudyTask


def _input_non_empty(prompt: str) -> str:
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Value cannot be empty. Please try again.")


def _input_int(prompt: str) -> int:
    while True:
        value = input(prompt).strip()
        if value.isdigit():
            return int(value)
        print("Please enter a valid number.")


def _parse_date(text: str) -> date:
    try:
        return date.fromisoformat(text)
    except ValueError as exc:
        raise ValueError("Invalid date format. Use YYYY-MM-DD.") from exc


def add_task(tasks: List[StudyTask]) -> None:
    print("\n--- Add New Task ---")
    subject = _input_non_empty("Subject: ")
    topic = _input_non_empty("Topic / Chapter: ")

    while True:
        date_text = input("Due date (YYYY-MM-DD): ").strip()
        try:
            due = _parse_date(date_text)
            break
        except ValueError as error:
            print(error)

    duration = _input_int("Planned duration (minutes): ")
    priority = _input_non_empty("Priority (Low / Medium / High): ")

    task = StudyTask(
        subject=subject,
        topic=topic,
        due_date=due,
        duration_minutes=duration,
        priority=priority,
    )
    tasks.append(task)
    print("✅ Task added successfully!")


def list_tasks(tasks: List[StudyTask]) -> None:
    if not tasks:
        print("\nNo tasks yet. Start by adding one! ✏️")
        return

    print("\n--- All Tasks ---")
    for index, task in enumerate(tasks, start=1):
        status = "✅" if task.is_completed else "⏳"
        print(
            f"{index}. [{status}] {task.subject} - {task.topic} "
            f"(due {task.due_date.isoformat()}, {task.duration_minutes} min, {task.priority})"
        )


def view_today_plan(tasks: List[StudyTask]) -> None:
    today = date.today()
    today_tasks = [t for t in tasks if t.due_date == today]

    if not today_tasks:
        print("\nNo tasks due today. You can revise or relax a bit 😌")
        return

    print("\n--- Today's Plan ---")
    for index, task in enumerate(today_tasks, start=1):
        status = "✅" if task.is_completed else "⏳"
        print(
            f"{index}. [{status}] {task.subject} - {task.topic} "
            f"({task.duration_minutes} min, {task.priority})"
        )


def mark_task_completed(tasks: List[StudyTask]) -> None:
    if not tasks:
        print("\nNo tasks to mark as completed.")
        return

    list_tasks(tasks)
    while True:
        choice = input("Enter task number to mark complete: ").strip()
        if not choice.isdigit():
            print("Please enter a valid number.")
            continue

        index = int(choice) - 1
        if 0 <= index < len(tasks):
            tasks[index].is_completed = True
            print("🎉 Task marked as completed!")
            break

        print("Invalid task number. Try again.")
