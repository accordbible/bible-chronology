# AccordBible Chronology (`bible-chronology`)

> **Structured, machine-readable biblical chronology datasets built for the Accord Bible Translation (`ABT`) study notes and open Bible research — in English, Traditional Chinese (`繁體中文`), and Simplified Chinese (`简体中文`).**

Compiled from years of personal biblical research notes and organized with AI model assistance into a clean, consistent 10-field Python schema, **`bible-chronology`** avoids false precision where scholars disagree: every entry pairs a primary date or range with mainstream **alternative dates**, external **anchor evidence**, an explicit **confidence rating**, and concise **analytical notes**.

> 🗓️ **Looking for Visual Book-by-Book Timelines?**
> The 66-book Markdown timelines and 198 high-resolution PNG timeline infographics previously stored here have been moved to their own dedicated repository: **[`accord-bible-timelines`](https://github.com/accordbible/accord-bible-timelines)**!

---

## Datasets

| File | Entries | Coverage | Scopes |
| --- | ---: | --- | --- |
| [`bible_events_HB_and_LXX.py`](bible_events_HB_and_LXX.py) | 83 | Primeval narrative to 4 BCE (Hebrew Bible & Septuagint) | `Both` (71), `LXX` (12) |
| [`bible_events_NT.py`](bible_events_NT.py) | 55 | c. 6–4 BCE to c. 65–95 CE (New Testament & early church) | `NT` (55) |

Each dataset is a standalone, zero-dependency Python module exporting a `bible_events` list of dictionaries. Complete localized copies are included side-by-side:
- **Traditional Chinese (`繁體中文`):** [`bible_events_HB_and_LXX_zh_Hant.py`](bible_events_HB_and_LXX_zh_Hant.py) · [`bible_events_NT_zh_Hant.py`](bible_events_NT_zh_Hant.py)
- **Simplified Chinese (`简体中文`):** [`bible_events_HB_and_LXX_zh_Hans.py`](bible_events_HB_and_LXX_zh_Hans.py) · [`bible_events_NT_zh_Hans.py`](bible_events_NT_zh_Hans.py) *(converted from Traditional Chinese via `opencc -c t2s`)*

---

## Eras Covered

- **Hebrew Bible & Septuagint (`bible_events_HB_and_LXX.py`):** Primeval Narrative, Patriarchs, Exodus & Conquest, Judges, United Monarchy, Divided Monarchy, Exile, Persian Period, Second Temple & Hellenistic, Hasmonean, Roman / Herodian.
- **New Testament (`bible_events_NT.py`):** Gospels & Herodian Context, Paul's Early Life, Roman Imperial Anchor, Ministry of Jesus, Early Church in Jerusalem, Paul's Conversion & Early Years, Paul's Missionary Journeys, Paul's Letters & Council, Paul's Imprisonments, Early Church & Roman Conflict, Paul's Final Ministry, Late NT Writings.

> **Note on NT framework:** The New Testament dataset preserves a South-Galatian Pauline chronology while documenting mainstream alternatives and external Roman/Jewish anchors in `alt_dates` and `analysis`.

---

## Schema

All files share the same 10-field entry schema:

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

---

## Quick Usage

```python
from bible_events_HB_and_LXX import bible_events as hb_lxx_events
from bible_events_NT import bible_events as nt_events

all_events = sorted(hb_lxx_events + nt_events, key=lambda e: e["year_sort"])

# Filter to Septuagint-specific entries
lxx_only = [e for e in hb_lxx_events if e["scope"] == "LXX"]

# Filter to high-confidence anchored events
anchored = [e for e in all_events if e["confidence"] == "High"]
```

---

## Releases

The [`v1.0.0`](https://github.com/accordbible/bible-chronology/releases/tag/v1.0.0) release provides standalone downloadable Python modules:
- [`bible_events_HB_and_LXX.py`](https://github.com/accordbible/bible-chronology/releases/download/v1.0.0/bible_events_HB_and_LXX.py)
- [`bible_events_NT.py`](https://github.com/accordbible/bible-chronology/releases/download/v1.0.0/bible_events_NT.py)

See the [Releases page](https://github.com/accordbible/bible-chronology/releases) for version history and release notes.

---

## Disclaimer & AccordBible Ecosystem

Because these personal notes were organized and harmonized with AI model assistance, please verify specific dates, references, and citations against primary and secondary sources for academic work. Corrections, additional anchors, and suggestions are welcome via issues or pull requests.

Explore the **[AccordBible](https://github.com/orgs/accordbible/repositories)** open-data ecosystem:
- **Companion Timelines:** [accord-bible-timelines](https://github.com/accordbible/accord-bible-timelines)
- **Translations:** [ABT](https://github.com/accordbible/ABT) · [ABT-TC](https://github.com/accordbible/ABT-TC) · [ABT-SC](https://github.com/accordbible/ABT-SC) · [ABT-LXX](https://github.com/accordbible/ABT-LXX) · [ABT-LXX-TC](https://github.com/accordbible/ABT-LXX-TC) · [ABT-LXX-SC](https://github.com/accordbible/ABT-LXX-SC)
- **Commentaries:** [accord-bible-study-commentary (`ABSC`)](https://github.com/accordbible/accord-bible-study-commentary) · [accord-bible-exegetical-commentary (`ABEC`)](https://github.com/accordbible/accord-bible-exegetical-commentary)

---

## Credits & License

Curated and directed by **[Eliran Wong](https://github.com/eliranwong)**, assisted by multiple AI models.

Digital distribution is freely permitted under **Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)** with proper attribution to **[Eliran Wong](https://github.com/eliranwong)** and AccordBible (`https://accordbible.org`). © 2027 **[Eliran Wong](https://github.com/eliranwong)**. For **printed publishing** or commercial permissions, please contact <support@accordbible.org>. See [`LICENSE.md`](LICENSE.md) for full details.
