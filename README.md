---
license: cc-by-4.0
pretty_name: Latinshift Latin–Romance–Germanic Lexical Dataset + etymology evals
language:
- la
- en
- es
- fr
- it
- pt
- de
tags:
- etymology
- linguistics
- latin
- multilingual
- benchmark
size_categories:
- n<1K
---

# Latinshift — Latin–Romance–Germanic Lexical Dataset + etymology evals

A small, checkable dataset of **227 Latin etyma** with their reflexes in six modern languages
(Italian, Spanish, French, Portuguese, English, German), IPA, a sound-change rule label,
and a relationship label for English and German — plus verifiable task sets built from it.

- Live English pages: <https://latinshift.com/en/>
- Interactive lookup tool: <https://latinshift.com/en/tools/sound-change-applier/>
- Chinese edition: <https://latinshift.com/>

## Dataset

| File | Rows | Columns |
|---|---:|---|
| `dataset/romance.tsv` | 227 | `latin, rule, ipa_la, es, ipa_es, it, ipa_it, fr, ipa_fr, pt, ipa_pt` |
| `dataset/en-de.tsv` | 227 | `latin, rule, ipa_la, en, rel_en, ipa_en, de, rel_de, ipa_de, note` |
| `dataset/lexicon.tsv` | 227 | `latin, lemma, pos, gloss_zh, gloss_en, culture` |

- Join the three files on `latin`; keys are unique and identical across files.
- `rule` codes: **R1–R9** inherited sound changes, **R0** learned borrowing (no change applied),
  **L0** early Germanic borrowing from Latin. See `dataset/README.md` for definitions.
- Missing values are `—`.
- **Version note**: this snapshot is **v3.2.0** (227 etyma, 2026-12-28). It adds 44 etyma
  built on the Latin roots *ducere, mittere, portare, specere, venire, tenere, ferre, stare,
  scribere* (mostly R4 `-tionem` nouns) on top of the 3 entries of the v3.1.1 working snapshot
  (`abolere`, `illum`, `unum`). The last archived version is **v3.1.0** (180 etyma, 2026-12-09,
  DOI [10.5281/zenodo.24991467](https://doi.org/10.5281/zenodo.24991467),
  concept DOI [10.5281/zenodo.24711481](https://doi.org/10.5281/zenodo.24711481)).
  The v3.2.0 deposit on Zenodo is pending; its DOI will be added here once published.

### License

Dataset: **CC BY 4.0** — attribution: Fei Han (韩飞), <https://latinshift.com>. See `dataset/LICENSE`.
Code (`evals/`): MIT. See `LICENSE`.

### Citation

```
Han, Fei. (2026).
拉丁语—罗曼语—日耳曼语对照数据集 (Version 3.1.0) [Data set].
Zenodo. https://doi.org/10.5281/zenodo.24991467  (latest archived version; v3.2.0 deposit pending)
```

## Evals (verifiable tasks from the dataset)

`evals/build_tasks.py` generates three JSONL task sets (deterministic, no model outputs):

| Task | File | Items | What the model must do | Grading |
|---|---:|---:|---|---|
| Rule classification | `evals/tasks/rule_classification.jsonl` | 227 | Given a Latin etymon and its es/it/fr/pt forms → pick the rule code (11 choices) | exact match |
| Form prediction | `evals/tasks/form_prediction.jsonl` | 227 | Given Latin, English gloss and rule description → predict es/it/fr/pt forms | per-language exact match (normalized) |
| Relationship label | `evals/tasks/relationship_en.jsonl` | 190 | Given Latin etymon and English word → choose `rel_en` label | exact match |

Rebuild tasks:

```bash
python3 evals/build_tasks.py
```

Dry-run a prompt (no API key needed):

```bash
python3 evals/run_eval.py --task rule --dry-run
python3 evals/run_eval.py --task form --dry-run
python3 evals/run_eval.py --task rel  --dry-run
```

Run with any OpenAI-compatible chat completions endpoint:

```bash
LLM_BASE_URL=https://.../v1 LLM_API_KEY=... LLM_MODEL=... \
  python3 evals/run_eval.py --task rule
```

Results are written to `evals/results/<task>-<model>.jsonl` with per-item scores.

### Notes on the tasks

- The dataset is a curated sample (227 etyma), not an exhaustive lexicon; memorization by a model
  is possible for well-known words. Use the tasks as a sanity check and a template for
  held-out extensions, not as a leaderboard.
- `rule_classification` labels follow the dataset's bookkeeping: `R0` marks learned borrowings,
  `L0` early Germanic borrowings; some rows are only decidable with that convention in mind.
- `relationship_en` covers the 190 rows that have an English counterpart (37 rows have `—`).

## Repository layout

```
dataset/     dataset snapshot (v3.2.0, 227 etyma) + README + LICENSE
evals/       build_tasks.py, run_eval.py, tasks/*.jsonl, tasks/stats.json
docs/        en-information-architecture.md (planned /en/ pages and tool spec)
```

## Links

- English: [Latin root facere](https://latinshift.com/en/latin-root-facere/) ·
  [Latin f → Spanish h](https://latinshift.com/en/latin-f-to-spanish-h/) ·
  [Latin → Spanish sound changes](https://latinshift.com/en/latin-to-spanish-sound-changes/) ·
  [All nine sound changes](https://latinshift.com/en/latin-sound-changes-list/) ·
  [Sound change applier](https://latinshift.com/en/tools/sound-change-applier/)
- Chinese: <https://latinshift.com/>
