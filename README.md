# Compare two Inspect AI runs question by question

[![Demo](https://github.com/orridian/osel-inspect-ai-demo/actions/workflows/demo.yml/badge.svg)](https://github.com/orridian/osel-inspect-ai-demo/actions/workflows/demo.yml)

Turn two Inspect AI JSON logs into scores and ask whether the difference is larger than chance. It uses [osel](https://github.com/orridian/osel), which runs on your computer: no account, no API key, no telemetry.

> The logs were made with Inspect AI's built-in mock model, so the format is real and the answers are **simulated**. `make_logs.py` makes them.

## Run it

You need Python 3.10 or newer.

```bash
git clone https://github.com/orridian/osel-inspect-ai-demo
cd osel-inspect-ai-demo
python -m venv .venv
source .venv/bin/activate        # Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**1. Turn the logs into scores.**

```bash
python inspect_to_scores.py baseline.json match a.jsonl
python inspect_to_scores.py candidate.json match b.jsonl
osel import scores a.jsonl -o a.json
osel import scores b.jsonl -o b.json
```

**2. Compare them.**

```bash
osel compare a.json b.json --paired-method auto
```

**3. Use it as a gate. This exits with 1, because the drop is real.**

```bash
osel check --baseline a.json --current b.json --tolerance 0 --require-ci --paired-method auto
```

## Use your own results

Convert your logs with `inspect log convert LOG.eval --to json --output-dir logs-json`, and use your scorer's name instead of `match`. This is an example script, not an official Inspect AI or osel importer.

Problems or questions: [osel issues](https://github.com/orridian/osel/issues).
Security problems: use GitHub's private vulnerability reporting on the osel repository.
