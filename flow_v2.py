import argparse
from pathlib import Path
from flow_config import load_steps
from flow_engine import execute
from flow_report import write_results

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("workflow")
    parser.add_argument("input")
    parser.add_argument("output")
    args = parser.parse_args()
    text = Path(args.input).read_text(encoding="utf-8")
    result,history = execute(text,load_steps(args.workflow))
    write_results(args.output,result,history)

if __name__ == "__main__":
    main()
