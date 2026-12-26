# Bach's English and French Suites, corrected

BWV 806–817 as MuseScore files, MusicXML and note tables: the transcription of the [DCML corpus](https://github.com/DCMLab/bach_en_fr_suites) (version 2.2), corrected against the *Neue Bach-Ausgabe* (NBA). Every change is listed, with the reason. At 20 places the text leaves the NBA for the manuscripts; what each copy has there is listed too.

**Draft.** 265 of the 713 places have not been checked by the editor yet; 241 of those change only the staff a note is written on. The list marks each one.

## What is here

| folder | what |
|---|---|
| `scores/mscx`, `scores/musicxml` | 89 movements, one file each |
| `notes` | one table a movement, in DCML's columns: every written note with bar, onset, length, spelling, voice and ties; one column added (`staff_shown`) |
| `changes/changes.tsv` | every note that differs from DCML's text: 713 places in 606 bars and 77 movements. `changes.json` has the same, grouped by place |
| `changes/notation.tsv` | what the corrections did to the notation around the notes: a rest put in, a slur left out, a mark moved |
| `manuscripts` | the departures from the NBA and what each copy has there (`departures.md`; as a table, `readings.tsv`) |
| `docs` | the editorial rules, the known gaps, the methods, the page maps |
| `compare/BWV812/index.html` | French Suite 1 side by side, bar under bar: this text, both NBA versions, the BGA, DCML and six manuscripts. **[Open it online](https://kclisp.github.io/bach-english-french-suites/compare/BWV812/)**, or from a download in a browser. The other suites don't have such a page yet |
| `index.html` | [the front page](https://kclisp.github.io/bach-english-french-suites/), with a download for each movement |
| `tools/compare.py` | checks that the list of changes is complete |

## The changes by kind

| kind | places | not yet checked | |
|---|---:|---:|---|
| DCML alone | 187 | 1 | DCML's reading is in none of the prints recorded: a slip of the transcription |
| later version | 53 |  | French Suites: DCML has the NBA's earlier version, we follow the later one |
| NBA, not BGA | 32 |  | DCML has the BGA's reading, we follow the NBA |
| NBA | 80 | 14 | the NBA's reading; what the other prints have was not recorded |
| departure | 20 |  | we leave the NBA for the manuscripts |
| part end | 10 |  | the last chord of a repeated part lasts to the end of its bar |
| two stems | 30 | 3 | a head with two stems is two notes, one with one stem is one |
| voice | 47 | 6 | a note belongs to another voice |
| staff | 246 | 241 | a note is written on the other staff; its voice stays |
| key signature | 7 |  | the signature the print has; no note changes |
| time signature | 1 |  | 3/2 for DCML's 6/4; no note changes |

## The text in short

- The English Suites follow NBA V/7 (Dürr, 1979), the French Suites NBA V/8, Version B, the later of the two versions it prints (Dürr, 1980): the main text, without the editor's additions (dotted ties, bracketed dots, small notes).
- The departures from it rest on the manuscripts, not on other editions.
- Voices follow the print's beams, stems and ties; one beam is one voice, also across the staves.
- Ornaments, grace notes, slurs and articulation are DCML's and **have not been checked**.

The rules in full: `docs/editorial-rules.md`. What is missing or unchecked: `docs/known-gaps.md`.

## Check it yourself

```
git clone https://github.com/DCMLab/bach_en_fr_suites
python3 tools/compare.py bach_en_fr_suites
```

It compares all 56,314 sounding notes with DCML's. It must end with "0 of them not in the list; 0 listed bars without a difference".

## How it was made

An optical reader (Audiveris) compared the prints with DCML's text bar by bar and showed where to look. The scans were then read by Claude (Anthropic's language model), and the editor decided on the rules, the departures and the places marked as checked. Details, with what the method missed: `docs/methods.md`.

## Licence and credit

Editor: Kenny Chen, 2026.

[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), as DCML's corpus, from which this is derived: attribution, no commercial use, the same licence for what you make of it. DCML's harmony labels are left out. The scans in `compare/` are not under this licence: they come from the NBA (Bärenreiter, 1980), the BGA, the Staatsbibliothek zu Berlin and Yale's Beinecke Library, and stay under their owners' terms. If you use this, please cite DCML's data report as well:

> Hentschel, J., Rammos, Y., Neuwirth, M., & Rohrmeier, M. (2025). A corpus and a modular infrastructure for the empirical study of (an)notated music. *Scientific Data*, 12(1), 685. https://doi.org/10.1038/s41597-025-04976-z
