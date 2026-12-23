"""Turn an Inspect AI JSON log into one row per question for `osel import scores`.

Usage: python inspect_to_scores.py LOG.json SCORER OUT.jsonl
A binary .eval log can be converted first with: inspect log convert LOG.eval --to json --output-dir logs-json
"""

import json
import sys

VALUES = {"C": 1.0, "I": 0.0, "P": 0.5, "N": 0.0}  # Inspect's own letters: correct, incorrect, partial, no answer


def main(log_path: str, scorer: str, out_path: str) -> None:
    with open(log_path, encoding="utf-8") as f:
        log = json.load(f)
    if log.get("status") != "success":
        raise SystemExit(f"{log_path}: the run did not finish (status {log.get('status')})")
    samples = log.get("samples") or []
    if len({s["epoch"] for s in samples}) > 1:
        raise SystemExit(f"{log_path}: this run repeats each question; average the epochs first")
    rows = []
    for s in samples:
        score = (s.get("scores") or {}).get(scorer)
        if score is None and not s.get("error"):
            raise SystemExit(f"{log_path}: question {s['id']} has no score from {scorer!r}")
        value = None if score is None else score["value"]
        value = VALUES[value] if isinstance(value, str) else value
        rows.append({"id": str(s["id"]), "score": value})
    if not rows:
        raise SystemExit(f"{log_path}: no questions found")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.writelines(json.dumps(r) + "\n" for r in rows)
    print(f"{out_path}: {len(rows)} questions")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        raise SystemExit(__doc__)
    main(*sys.argv[1:])
