# AQEF Textbook — source

This source holds the text of **First Edition 1.2** (December 2026).

| File | Content |
|---|---|
| `src/edition.txt` | Edition and date, for the footer |
| `src/00-front-matter.md` | Title page and the pages before Contents |
| `src/01-chapter-1.md` … `src/15-chapter-15.md` | Chapters |
| `src/16-appendix-a.md` … `src/20-appendix-e.md` | Appendices A to E |
| `src/figures/` | Figures |
| `build/build.py` | Builds the Word file and the PDF |

```
python3 build/build.py AQEF_Textbook_First_Edition_v1.2
```

Requirements: Python 3 with `python-docx` and `pymupdf`; LibreOffice; the font Carlito. The
Markdown used is small, and is described at the top of the script. Contents and page numbers
are made by the build.

**How this source was made.** The source of 1.1 was lost. This one was rebuilt from the
published 1.1 PDF; a book built from it matched that PDF word for word, except for repeated
table headers and a few typographical faults, which were corrected. Version 1.2 was then
written on it.
