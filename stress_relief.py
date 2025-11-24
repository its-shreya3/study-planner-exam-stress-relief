from __future__ import annotations

import random
from typing import List

BREATHING_STEPS: List[str] = [
    "Sit comfortably and relax your shoulders.",
    "Inhale slowly through your nose for 4 seconds.",
    "Hold your breath for 4 seconds.",
    "Exhale gently through your mouth for 4 seconds.",
    "Pause for 4 seconds, then repeat 3–5 times.",
]

QUICK_TIPS: List[str] = [
    "Use 25-minute focus sessions with 5-minute breaks (Pomodoro).",
    "Keep a water bottle nearby – hydration helps concentration.",
    "Put your phone on silent during study time.",
    "Revise the last 10 minutes of every study block.",
]

QUOTES: List[str] = [
    "Small steps every day lead to big results.",
    "You don’t need to be perfect, just consistent.",
    "Do your best today; your future self will thank you.",
]


def show_breathing_exercise() -> None:
    print("\n🧘‍♀️  4-4-4 Breathing Exercise")
    for step in BREATHING_STEPS:
        print(f"- {step}")


def show_quick_tip() -> None:
    tip = random.choice(QUICK_TIPS)
    print("\n💡 Quick Tip:")
    print(f"> {tip}")


def show_motivational_quote() -> None:
    quote = random.choice(QUOTES)
    print("\n✨ Motivational Quote:")
    print(f'"{quote}"')
