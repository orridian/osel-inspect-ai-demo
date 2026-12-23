"""Made the two logs in this folder with Inspect AI's built-in mock model: pip install inspect-ai; python make_logs.py

The answers are chosen here, so this is SIMULATED data in Inspect's real log format. No model was called.
"""

import json
from pathlib import Path

from inspect_ai import Task, eval
from inspect_ai.dataset import Sample
from inspect_ai.model import ModelOutput, get_model
from inspect_ai.scorer import match

QUESTIONS = [Sample(id=f"sum-{i:02d}", input=f"What is {i} + {i + 7}?", target=str(2 * i + 7)) for i in range(1, 41)]
WRONG = {"baseline": {3, 9, 14, 22, 31}, "candidate": {3, 5, 9, 11, 14, 17, 20, 22, 26, 28, 31, 33, 38}}

for name, wrong in WRONG.items():
    answers = [ModelOutput.from_content("mockllm/model", "I do not know" if i in wrong else str(2 * i + 7)) for i in range(1, 41)]
    log = eval(Task(dataset=QUESTIONS, scorer=match(), name=name), model=get_model("mockllm/model", custom_outputs=answers),
               log_dir="logs", log_format="json", max_connections=1, max_samples=1, display="none")[0]
    data = json.loads(Path(log.location.removeprefix("file:///")).read_text(encoding="utf-8"))
    data["eval"].pop("revision", None)  # the maker's own git commit
    for sample in data["samples"]:
        sample.pop("events", None)  # long, and not needed here
    Path(f"{name}.json").write_text(json.dumps(data, indent=1), encoding="utf-8")
