#!/usr/bin/env python3
"""Minimal OpenAI-compatible eval runner for the Latinshift etymology tasks.

Usage:
  python3 evals/run_eval.py --task rule --dry-run          # print first prompt
  LLM_BASE_URL=... LLM_API_KEY=... LLM_MODEL=... \
      python3 evals/run_eval.py --task rule                # run + score
Tasks: rule | form | rel
No external dependencies; uses urllib.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
TASKS = HERE / "tasks"
RESULTS = HERE / "results"

RULE_DESCRIPTIONS = {
    "R1": "Latin f- becomes Spanish h-",
    "R2": "Latin -ct- becomes Italian -tt-, Spanish -ch-, French/Portuguese -it-",
    "R3": "Latin cl-, pl-, fl- become Spanish ll-, Italian chi-/pi-/fi-, Portuguese ch-",
    "R4": "Latin -tionem suffix",
    "R5": "intervocalic p, t, c voice or are lost",
    "R6": "Latin au becomes o",
    "R7": "short e/o in a stressed syllable become Spanish ie/ue",
    "R8": "medial -cl- (mostly from -culus) becomes Spanish -j-, Italian -cchi-, Portuguese -lh-",
    "R9": "intervocalic d is lost in Spanish, Portuguese and French; Italian keeps it",
    "R0": "learned borrowing; the sound change did not apply",
    "L0": "early Germanic borrowing from Latin",
}
REL_EN = {
    "派生": "inherited",
    "书面借词": "learned borrowing from written Latin",
    "转借词": "borrowed via another modern language",
    "早期借词": "early Germanic borrowing",
    "同源": "cognate only",
    "无关": "unrelated",
    "—": "no counterpart",
}
FILES = {"rule": "rule_classification.jsonl", "form": "form_prediction.jsonl", "rel": "relationship_en.jsonl"}


def make_prompt(task: str, item: dict) -> str:
    if task == "rule":
        choices = "\n".join(f"{c}: {RULE_DESCRIPTIONS[c]}" for c in item["choices"])
        r = item["romance"]
        return (
            "You are given a Latin etymon and its modern Spanish, Italian, French and Portuguese forms.\n"
            f"Latin: {item['latin']}\nSpanish: {r['es']}\nItalian: {r['it']}\nFrench: {r['fr']}\nPortuguese: {r['pt']}\n\n"
            f"Rule codes:\n{choices}\n\n"
            "Which single rule code best explains the Romance forms? "
            'Reply with JSON only: {"answer": "<code>"}'
        )
    if task == "form":
        return (
            "Predict the modern Spanish, Italian, French and Portuguese forms of this Latin etymon.\n"
            f"Latin: {item['latin']}\nEnglish gloss: {item['gloss_en']}\n"
            f"Rule: {item['rule']} ({item['rule_description']})\n\n"
            'Reply with JSON only: {"es": "...", "it": "...", "fr": "...", "pt": "..."}'
        )
    if task == "rel":
        labels = "; ".join(f"{lab} = {REL_EN[lab]}" for lab in item["choices"] if lab != "派生")
        return (
            f"Latin etymon: {item['latin']}\nEnglish word: {item['english']}\n\n"
            f"How does the English word relate to the Latin etymon? Labels: {labels}.\n"
            'Reply with JSON only: {"answer": "<label>"}'
        )
    raise ValueError(task)


def call_llm(prompt: str) -> str:
    base = os.environ["LLM_BASE_URL"].rstrip("/")
    key = os.environ["LLM_API_KEY"]
    model = os.environ["LLM_MODEL"]
    body = json.dumps({
        "model": model,
        "temperature": 0,
        "messages": [{"role": "user", "content": prompt}],
    }).encode()
    req = urllib.request.Request(
        f"{base}/chat/completions", data=body,
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {key}"},
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        data = json.load(resp)
    return data["choices"][0]["message"]["content"]


def parse_json(text: str) -> dict:
    m = re.search(r"\{.*\}", text, re.S)
    if not m:
        return {}
    try:
        return json.loads(m.group(0))
    except json.JSONDecodeError:
        return {}


def norm(s: str) -> str:
    return s.strip().casefold()


def score(task: str, item: dict, pred: dict) -> float:
    if task == "form":
        gold = item["answer"]
        hits = [norm(str(pred.get(k, ""))) == norm(gold[k]) for k in ("es", "it", "fr", "pt")]
        return sum(hits) / 4.0
    return 1.0 if norm(str(pred.get("answer", ""))) == norm(item["answer"]) else 0.0


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--task", choices=sorted(FILES), required=True)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    items = [json.loads(line) for line in (TASKS / FILES[args.task]).read_text(encoding="utf-8").splitlines() if line.strip()]
    if args.dry_run:
        print(make_prompt(args.task, items[0]))
        return

    model = os.environ.get("LLM_MODEL", "unknown")
    RESULTS.mkdir(exist_ok=True)
    out_path = RESULTS / f"{args.task}-{model.replace('/', '_')}.jsonl"
    if args.limit:
        items = items[: args.limit]
    total, n = 0.0, 0
    with out_path.open("w", encoding="utf-8") as f:
        for item in items:
            raw = call_llm(make_prompt(args.task, item))
            pred = parse_json(raw)
            s = score(args.task, item, pred)
            total += s
            n += 1
            f.write(json.dumps({"id": item["id"], "pred": pred, "raw": raw, "score": s}, ensure_ascii=False) + "\n")
            print(f"{item['id']}  {s:.2f}")
    print(f"\n{args.task}  n={n}  score={total / max(n, 1):.4f}  -> {out_path}")


if __name__ == "__main__":
    main()
