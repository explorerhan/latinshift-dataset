#!/usr/bin/env python3
"""Build verifiable etymology tasks from the Latinshift dataset (v3.2.0).

Outputs JSONL files in evals/tasks/:
  - rule_classification.jsonl  : identify the sound-change rule class from a Latin
                                 etymon and its four Romance reflexes
  - form_prediction.jsonl      : predict es/it/fr/pt reflexes from the Latin form
                                 and the rule label
  - relationship_en.jsonl      : label how the English word relates to the Latin
                                 etymon (learned borrowing, loan via another
                                 language, early Germanic borrowing, cognate,
                                 unrelated, or no counterpart)

Dataset: Han, Fei. (2026). Latin-Romance-Germanic Lexical Dataset (v3.2.0),
CC BY 4.0. Archived version 3.2.0: https://doi.org/10.5281/zenodo.25795571 (previous version 3.1.0: https://doi.org/10.5281/zenodo.24991467)
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "dataset"
OUT = Path(__file__).resolve().parent / "tasks"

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

REL_LABELS = list(REL_EN.keys())  # Chinese labels as stored in the dataset


def read_tsv(path: Path) -> list[dict]:
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def write_jsonl(path: Path, rows: list[dict]) -> None:
    with path.open("w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    rom = {r["latin"]: r for r in read_tsv(DATA / "romance.tsv")}
    ende = {r["latin"]: r for r in read_tsv(DATA / "en-de.tsv")}
    lex = {r["latin"]: r for r in read_tsv(DATA / "lexicon.tsv")}

    keys = sorted(rom)
    assert keys == sorted(ende) == sorted(lex), "key sets differ"

    # 1. rule classification
    rule_items = []
    for i, k in enumerate(keys, 1):
        r = rom[k]
        rule_items.append({
            "id": f"rule-{i:03d}",
            "latin": k,
            "romance": {"es": r["es"], "it": r["it"], "fr": r["fr"], "pt": r["pt"]},
            "choices": sorted(RULE_DESCRIPTIONS),
            "answer": r["rule"],
        })
    write_jsonl(OUT / "rule_classification.jsonl", rule_items)

    # 2. form prediction (include gloss + rule description, not the forms)
    form_items = []
    for i, k in enumerate(keys, 1):
        r = rom[k]
        l = lex[k]
        form_items.append({
            "id": f"form-{i:03d}",
            "latin": k,
            "gloss_en": l["gloss_en"],
            "rule": r["rule"],
            "rule_description": RULE_DESCRIPTIONS[r["rule"]],
            "answer": {"es": r["es"], "it": r["it"], "fr": r["fr"], "pt": r["pt"]},
        })
    write_jsonl(OUT / "form_prediction.jsonl", form_items)

    # 3. English relationship label (skip rows with no English counterpart)
    rel_items = []
    n = 0
    for k in keys:
        e = ende[k]
        if e["en"] == "—":
            continue
        n += 1
        rel_items.append({
            "id": f"rel-{n:03d}",
            "latin": k,
            "english": e["en"],
            "choices": REL_LABELS,
            "choices_en": {lab: REL_EN[lab] for lab in REL_LABELS},
            "answer": e["rel_en"],
        })
    write_jsonl(OUT / "relationship_en.jsonl", rel_items)

    stats = {
        "dataset_version": "3.2.0",
        "n_etyma": len(keys),
        "n_rule_classification": len(rule_items),
        "n_form_prediction": len(form_items),
        "n_relationship_en": len(rel_items),
        "rule_counts": {r: sum(1 for x in rule_items if x["answer"] == r)
                        for r in sorted(RULE_DESCRIPTIONS)},
        "rel_en_counts": {lab: sum(1 for x in rel_items if x["answer"] == lab)
                          for lab in REL_LABELS},
    }
    (OUT / "stats.json").write_text(json.dumps(stats, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(stats, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
