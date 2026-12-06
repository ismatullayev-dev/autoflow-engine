# AutoFlow Engine v2.0
AI-assisted Python learning project for Ismatullayev Kamronbek.
JSON-driven text transformations with validation and execution reports.
No shell execution or arbitrary code evaluation.

## Run
Python 3.10+, standard library only.
```bash
python flow_v2.py workflow.example.json input.txt output.txt
python -m unittest discover -v
```
Create input.txt first. Output and JSON report must not already exist.

## Modules
flow_config.py loads workflow; flow_steps.py implements transformations;
flow_engine.py runs steps; flow_report.py saves results; flow_v2.py provides CLI;
test_flow_v2.py tests successful and failing pipelines.
Original code remains available.
