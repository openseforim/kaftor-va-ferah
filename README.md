# Estori ha-Parḥi, *Kaftor va-Feraḥ* (`כפתור ופרח`)

Paragraph-aligned Hebrew text and English translation of the geography and realia chapters of Estori ha-Parḥi's *Kaftor va-Feraḥ* (1322), based on Abraham Moses Luncz's annotated edition (Jerusalem 1897–1899).

Reader: <https://openseforim.org/kaftor-va-ferah/>

## Status

| Part | Section | Pages (Luncz Vol. 1–2) | Status |
|---|---|---|---|
| 1 | Chapter 6 (part 1): Jerusalem and the Temple site | `v1_p113+1`–`v1_p128-1` (pp. 72–87) | Published |
| 2 | Chapter 6 (part 2): The Temple Mount, its gates, and the geography of Jerusalem | `v1_p128+1`–`v1_p147-1` (pp. 87–105; skips unnumbered Schick plate `v1_p132`) | Published |
| 3 | Chapter 6 (part 3): The concealed Temple site and mourning for Jerusalem | `v1_p147+1`–`v1_p149-3` (pp. 105–107) | Published |
| — | Chapter 6 (part 4), Chapters 7–9, 11, 16 | Remainder of core geography & realia | Planned |

## Sources and Method

- **Base text:** A. M. Luncz, Jerusalem 1897–1899 (public domain), digitized at HebrewBooks [32811](https://hebrewbooks.org/32811) (Part 1) and [32812](https://hebrewbooks.org/32812) (Part 2).
- **OCR:** Kraken with PP-OCRv6 (`data/he_raw/`), proofread line by line against 2× strips of the scan (`data/he/`). Printed spelling, abbreviations, and Luncz's public-domain footnotes are preserved.
- **Translation:** By Gemini (Google), directed and reviewed by Ezra Brand (`data/en/`). References are checked against local Sefaria corpora; uncertain readings are marked `⚠n` and explained in `part-NN.notes.json`.
- **Site build:** `py -3.13 -I scripts/make_scans.py ...` and `py -3.13 -I scripts/build_site.py` (uses `../openseforim-site/tools/oslib.py`).

## Licence

Texts and translation: [CC BY-SA 4.0](LICENSE).
