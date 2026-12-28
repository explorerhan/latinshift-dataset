# Latin–Romance–Germanic Lexical Dataset

Fei Han (韩飞) · Version 3.2.0 (2026-12-28) · 227 etyma · 6 languages · CC BY 4.0

> Version 3.2.0 is prepared for Zenodo; the deposit is pending. The last archived version is 3.1.0 (180 etyma, 2026-12-09, DOI 10.5281/zenodo.24991467), which remains available as a separate version.

---

## Contents

| File | Rows | Description |
|---|---|---|
| `romance.tsv` | 227 | Latin → Italian, Spanish, French, Portuguese: forms, IPA, sound-change rule |
| `en-de.tsv` | 227 | Latin → English, German: forms, IPA, relationship label |
| `lexicon.tsv` | 227 | Lemma, part of speech, Chinese/English gloss, cultural note |
| `README.md` | — | This file |
| `LICENSE` | — | CC BY 4.0 notice and attribution text |

All files are UTF-8, tab-separated, with a header row. Join on the `latin` column; the three files contain the same 227 keys.

## Key field

`latin` holds the inflected form used in the table, usually the accusative for nouns and the infinitive for verbs. The dictionary lemma is in `lexicon.tsv` (`lemma` column).

## Rule codes (`rule`)

| Code | Meaning |
|---|---|
| `R1` | Latin f- → Spanish h- |
| `R2` | -ct- → Italian -tt-, Spanish -ch-, French/Portuguese -it- |
| `R3` | cl-, pl-, fl- → Spanish ll-, Italian chi-/pi-/fi-, Portuguese ch- |
| `R4` | -tionem suffix |
| `R5` | intervocalic p, t, c voiced or lost |
| `R6` | au → o |
| `R7` | short e/o in a stressed syllable → Spanish ie/ue |
| `R8` | medial -cl- (mostly from -culus) → Spanish -j-, Italian -cchi-, Portuguese -lh- |
| `R9` | intervocalic d lost in Spanish, Portuguese and French; Italian keeps it |
| `R0` | learned borrowing; the sound change did not apply |
| `L0` | early Germanic borrowing from Latin |

## Relationship labels (`rel_en`, `rel_de`)

`派生` inherited · `书面借词` learned borrowing from written Latin · `转借词` borrowed via another modern language · `早期借词` early Germanic borrowing · `同源` cognate only · `无关` unrelated · `—` no counterpart.

## Notes

- Chinese text uses Simplified Chinese.
- IPA is broad: stress, nasal vowels and consonant length are marked; tie bars and allophonic diacritics are omitted for cross-language comparability.
- Missing values are the em dash `—`, never an empty cell.
- English has no `派生` rows: English is not a Romance language, so every Latin-derived English word is a borrowing.

## License

CC BY 4.0. Attribution: Fei Han (韩飞), https://latinshift.com

## Citation

```
Han, Fei. (2026).
拉丁语—罗曼语—日耳曼语对照数据集 (Version 3.1.0) [Data set].
Zenodo. https://doi.org/10.5281/zenodo.24991467  (latest archived version; 3.2.0 deposit pending)
Concept DOI: https://doi.org/10.5281/zenodo.24711481
```
