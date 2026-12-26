# bible-chronology

Bible chronology datasets built for the making of **ABT study notes**.

These datasets are compiled from **years of personal notes** and were **recently organized and structured with AI model assistance** into a consistent, machine-readable format. Rather than claiming false precision where scholars disagree, each entry pairs a primary date or range with alternative views, anchor evidence, a confidence rating, and concise analytical notes.

## Datasets

| File | Entries | Coverage | Scopes |
| --- | ---: | --- | --- |
| [`bible_events_HB_and_LXX.py`](bible_events_HB_and_LXX.py) | 83 | Primeval narrative to 4 BCE (Hebrew Bible & Septuagint) | `Both` (71), `LXX` (12) |
| [`bible_events_NT.py`](bible_events_NT.py) | 55 | c. 6–4 BCE to c. 65–95 CE (New Testament & early church) | `NT` (55) |

Each file is a standalone Python module exporting a `bible_events` list of dictionaries. Traditional Chinese (`*_zh_Hant.py`) and Simplified Chinese (`*_zh_Hans.py`, converted via `opencc -c t2s`) copies are also included.

## Book-by-Book Timelines & Images

The [`book-by-book-timelines/`](book-by-book-timelines/README.md) directory contains detailed chronological timelines (Markdown) and high-resolution infographic images (PNG) for all **66 canonical books** across three languages:

- **English:** [`English/`](book-by-book-timelines/English/) · [`English/images/`](book-by-book-timelines/English/images/)
- **Traditional Chinese (繁體中文):** [`TraditionalChinese/`](book-by-book-timelines/TraditionalChinese/) · [`TraditionalChinese/images/`](book-by-book-timelines/TraditionalChinese/images/)
- **Simplified Chinese (简体中文):** [`SimplifiedChinese/`](book-by-book-timelines/SimplifiedChinese/) · [`SimplifiedChinese/images/`](book-by-book-timelines/SimplifiedChinese/images/)

> **AI-generated content notice:** The book-by-book timelines (66 books × 3 languages) and their rendered PNG infographic images were **generated with AI models**, aligned with the repository's `bible_events_*.py` datasets. Simplified Chinese versions were converted from Traditional Chinese using `opencc -c t2s`.

### Eras Covered

- **Hebrew Bible & Septuagint (`bible_events_HB_and_LXX.py`)**: Primeval Narrative, Patriarchs, Exodus & Conquest, Judges, United Monarchy, Divided Monarchy, Exile, Persian Period, Second Temple & Hellenistic, Hasmonean, Roman / Herodian.
- **New Testament (`bible_events_NT.py`)**: Gospels & Herodian Context, Paul’s Early Life, Roman Imperial Anchor, Ministry of Jesus, Early Church in Jerusalem, Paul’s Conversion & Early Years, Paul’s Missionary Journeys, Paul’s Letters & Council, Paul’s Imprisonments, Early Church & Roman Conflict, Paul’s Final Ministry, Late NT Writings.

> **Note on NT framework:** The New Testament dataset preserves a South-Galatian Pauline chronology while documenting mainstream alternatives and external Roman/Jewish anchors in `alt_dates` and `analysis`.

## Schema

Both files share the same 10-field entry schema:

| Field | Type | Description |
| --- | --- | --- |
| `year` | `str` | Display-ready primary scholarly date or range (BCE/CE). |
| `year_sort` | `int \| None` | Integer sort key (negative for BCE, positive for CE). |
| `era` | `str` | Broad historical period label. |
| `scope` | `str` | Dataset filter tag: `'OT'`, `'LXX'`, `'Both'`, or `'NT'`. |
| `event` | `str` | Descriptive event title. |
| `reference` | `str` | Scripture and ancient-source citations (e.g., Josephus). |
| `alt_dates` | `str` | Mainstream alternative date(s), or an empty string. |
| `anchor_evidence` | `str` | External archaeological, astronomical, epigraphic, or literary anchor/method. |
| `confidence` | `str` | Reliability rating: `'High'`, `'Medium'`, `'Low'`, or `'Debated'`. |
| `analysis` | `str` | Deduction rationale, scholarly consensus vs. disagreement, and MT/LXX differences where relevant. |

## Releases

The latest release ([`v1.0.0`](https://github.com/accordbible/bible-chronology/releases/tag/v1.0.0)) provides both datasets as standalone downloadable Python modules:

- [`bible_events_HB_and_LXX.py`](https://github.com/accordbible/bible-chronology/releases/download/v1.0.0/bible_events_HB_and_LXX.py)
- [`bible_events_NT.py`](https://github.com/accordbible/bible-chronology/releases/download/v1.0.0/bible_events_NT.py)

See the [Releases page](https://github.com/accordbible/bible-chronology/releases) for version history and release notes.

## Usage

```python
from bible_events_HB_and_LXX import bible_events as hb_lxx_events
from bible_events_NT import bible_events as nt_events

all_events = sorted(hb_lxx_events + nt_events, key=lambda e: e["year_sort"])

# Filter to Septuagint-specific entries
lxx_only = [e for e in hb_lxx_events if e["scope"] == "LXX"]

# Filter to high-confidence anchored events
anchored = [e for e in all_events if e["confidence"] == "High"]
```

## Disclaimer & Contributions

Because the original personal notes were recently reorganized and harmonized with AI assistance—and the book-by-book timelines and infographic images were generated with AI models—please verify specific dates, references, and citations against primary and secondary sources for academic work. Corrections, additional anchors, and suggestions are welcome via issues or pull requests.

## License

<a href="https://github.com/accordbible/bible-chronology">AccordBible Chronology & Timelines</a> © 2026 by <a href="https://github.com/accordbible">AccordBible</a> is licensed under <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/">Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International</a><img src="https://mirrors.creativecommons.org/presskit/icons/cc.svg" alt="" style="max-width: 1em;max-height:1em;margin-left: .2em;"><img src="https://mirrors.creativecommons.org/presskit/icons/by.svg" alt="" style="max-width: 1em;max-height:1em;margin-left: .2em;"><img src="https://mirrors.creativecommons.org/presskit/icons/nc.svg" alt="" style="max-width: 1em;max-height:1em;margin-left: .2em;"><img src="https://mirrors.creativecommons.org/presskit/icons/sa.svg" alt="" style="max-width: 1em;max-height:1em;margin-left: .2em;">
