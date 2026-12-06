import json
from pathlib import Path

def load_steps(path):
    steps = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(steps,list) or not all(isinstance(s,dict) and isinstance(s.get("type"),str) for s in steps):
        raise ValueError("Expected a list of step objects")
    return steps
