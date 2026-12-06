"""Declarative workflows using predefined text operations."""
import json,argparse
from pathlib import Path
OPERATIONS={"strip":str.strip,"upper":str.upper,"lower":str.lower,"reverse":lambda s:s[::-1]}
def execute(text,steps):
    for step in steps:
        if step not in OPERATIONS:
            raise ValueError(f"Unsupported step: {step}")
        text=OPERATIONS[step](text)
    return text
def main():
    p=argparse.ArgumentParser()
    p.add_argument("workflow")
    a=p.parse_args()
    config=json.loads(Path(a.workflow).read_text(encoding="utf-8"))
    print(execute(config["text"],config["steps"]))
if __name__=="__main__": main()
