from __future__ import annotations

from datetime import date
from typing import List

from flask import Flask, redirect, render_template, request, url_for

from models import StudyTask
from storage import load_data, save_data
from stress_relief import QUICK_TIPS, QUOTES

app = Flask(__name__)


def _get_tasks() -> List[StudyTask]:
    return load_data()["tasks"]


def _save_tasks(tasks: List[StudyTask]) -> None:
    save_data({"tasks": tasks})


@app.route("/")
def index():
    tasks = _get_tasks()
    today = date.today()
    return render_template(
        "index.html",
        tasks=tasks,
        today=today,
    )


@app.route("/add", methods=["POST"])
def add_task_web():
    subject = request.form.get("subject", "").strip()
    topic = request.form.get("topic", "").strip()
    due_date_text = request.form.get("due_date", "").strip()
    duration_text = request.form.get("duration", "").strip()
    priority = request.form.get("priority", "Medium").strip()

    if not subject or not topic or not due_date_text or not duration_text:
        # In a real app, you'd show a message; for now just go back.
        return redirect(url_for("index"))

    due = date.fromisoformat(due_date_text)
    duration = int(duration_text)

    tasks = _get_tasks()
    tasks.append(
        StudyTask(
            subject=subject,
            topic=topic,
            due_date=due,
            duration_minutes=duration,
            priority=priority,
        )
    )
    _save_tasks(tasks)
    return redirect(url_for("index"))


@app.route("/complete/<int:index>", methods=["POST"])
def complete_task_web(index: int):
    tasks = _get_tasks()
    if 0 <= index < len(tasks):
        tasks[index].is_completed = True
        _save_tasks(tasks)
    return redirect(url_for("index"))


@app.context_processor
def inject_stress_content():
    # Just pick the first tip/quote; you can randomize later.
    tip = QUICK_TIPS[0]
    quote = QUOTES[0]
    return {"tip": tip, "quote": quote}


if __name__ == "__main__":
    app.run(debug=True)
