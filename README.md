# 📘 Study Planner for Exam–Stress Relief

A lightweight CLI + Web-based study planner with built‑in stress‑relief features.

## 📌 Overview
The Study Planner for Exam–Stress Relief helps students organize study tasks and manage exam stress with features like:
- Task creation and tracking
- Today’s study plan
- Stress‑relief tools
- JSON‑based storage
- Optional Flask web interface

## 🗂️ Project Structure
```
Study-Planner/
├── main.py                     # Entry point – starts the CLI app
├── planner.py                  # Core study planning logic
├── stress_relief.py            # Stress-relief features & exercises
├── models.py                   # Data models (Task, Session, etc.)
├── storage.py                  # JSON-based data handling
├── utils.py                    # Helper utilities
├── web_app.py                  # Optional Flask web UI
├── study_data.json             # Stores tasks, notes, progress

├── README.md                   # Project documentation
├── requirements.txt            # Python dependencies

├── data/                       # Additional datasets (optional)
│   └── sample_tasks.json

├── templates/                  # HTML templates for Flask UI
│   ├── index.html
│   ├── planner.html
│   └── stress_relief.html

├── static/                     # Static assets for web UI
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── script.js
│   └── images/
│       └── logo.png

├── tests/                      # Unit tests
│   ├── test_planner.py
│   ├── test_storage.py
│   ├── test_utils.py
│   └── test_models.py

└── logs/                       # Log files (optional)
    └── app.log

```

## 🔧 Requirements
- Python 3.9+
- Flask (optional, for web)

Install:
```bash
pip install flask
```

## 🚀 Run CLI
```bash
python main.py
```

## 🚀 Run Web App
```bash
python web_app.py
```
Then open: `http://127.0.0.1:5000/`

## 💾 Storage
Tasks are stored in `study_data.json` automatically.

## 🧠 Features
- Add task  
- List tasks  
- Today’s plan  
- Mark completed  
- Stress‑relief routines  
- JSON persistence  
- Web interface

## 🛠 Future Enhancements
- User accounts  
- Notifications  
- Pomodoro timer  
- Dark mode UI  

## 📄 License
Free for personal or educational use.
