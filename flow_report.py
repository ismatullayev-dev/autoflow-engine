import json
from pathlib import Path

def write_results(output, text, history):
    path = Path(output)
    report = path.with_suffix(path.suffix+".json")
    if path.exists() or report.exists():
        raise FileExistsError("Choose a new output path")
    with path.open("x", encoding="utf-8") as f:
        f.write(text)
    with report.open("x", encoding="utf-8") as f:
        json.dump(history,f,indent=2)
