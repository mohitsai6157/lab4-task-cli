import json
from pathlib import Path

path = Path("tasks.json")
tasks = json.loads(path.read_text(encoding="utf-8")) if path.exists() else []
for number, task in enumerate(tasks, start=1):
    print(f"{number}. {task}")
