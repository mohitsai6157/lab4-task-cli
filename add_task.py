import json
import sys
from pathlib import Path

path = Path("tasks.json")
title = " ".join(sys.argv[1:])
title = title.strip()
if not title:
    raise SystemExit("Enter a task title.")
tasks = json.loads(path.read_text(encoding="utf-8")) if path.exists() else []
tasks.append(title)
path.write_text(json.dumps(tasks, indent=2), encoding="utf-8")
print("Added:", title)
