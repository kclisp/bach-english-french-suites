# Bach's English and French Suites, corrected

BWV 806–817 as MuseScore files, MusicXML and note tables: the [transcription](https://github.com/DCMLab/bach_en_fr_suites) by the Digital and Cognitive Musicology Lab (DCML, version 2.2), corrected against the New Bach Edition (*Neue Bach-Ausgabe*, NBA). Every change is listed, with the reason. At 22 places this edition follows the manuscripts against the NBA; what each manuscript has there is listed too. The last chords of repeated parts follow a rule of their own (rule 4 in `docs/editorial-rules.md`).

**Draft.** A *place* is one bar with one kind of change, however many notes change in it. 263 of the 1093 places in the list have not been checked by the editor yet, 6 of them only in part; 242 of the 263 change only the staff a note is written on. 314 more places only give a voice another number, by a rule the editor approved with a sample of them. The list marks each one. Only French Suite 1 was read through against the NBA; in the others, mainly the bars a program had marked.

## What is here

| folder | what |
|---|---|
| `scores/mscx`, `scores/musicxml` | 89 movements, one file each |
| `notes` | one table per movement, in DCML's columns: every written note with bar, onset, length, spelling, voice and ties; two columns added: `staff_shown`, the staff the note is drawn on, and, in BWV 811–817, `line`, the melodic line it belongs to. `line_links.tsv`: the 30 places where one line joins another or parts from it |
| `changes/changes.tsv` | every note that differs from DCML's score: 1083 places in 856 bars and 79 movements; and 10 places where only the NBA differs and DCML's note stays. `changes.json` has the same, grouped by place |
| `changes/notation.tsv` | what the corrections did to the notation around the notes: a rest put in, a slur left out, a mark moved |
| `manuscripts` | the places where this edition differs from the NBA, and what each manuscript has there (`departures.md`; as a table, `readings.tsv`) |
| `docs` | the editorial rules, the known gaps, the methods, the page maps |
| `compare/BWV812/index.html` | French Suite 1 side by side, bar under bar: this edition, both versions in the NBA, the old Bach-Gesellschaft edition (BGA), DCML's score and six manuscripts. **[Open it online](https://kclisp.github.io/bach-english-french-suites/compare/BWV812/)**, or from a download in a browser. The other suites don't have such a page yet |
| `index.html` | [the front page](https://kclisp.github.io/bach-english-french-suites/), with a download for each movement |
| `tools/compare.py` | checks that the list of changed notes is complete |

## The changes by kind

| kind | places | not yet checked | meaning |
|---|---:|---:|---|
| DCML alone | 204 | 2 | DCML's reading is in none of the prints recorded, so it is probably a slip of the transcription (at some places in the French Suites the BGA was not recorded) |
| later version | 75 | 6 | French Suites: DCML has the NBA's earlier version, this edition the later one |
| NBA, not BGA | 53 | 1 | DCML has the BGA's reading, this edition the NBA's |
| NBA | 15 | 3 | the NBA's reading; it was not recorded for every print whether it has DCML's |
| departure | 22 | none | this edition follows the manuscripts against the NBA |
| part end | 10 | none | the last chord of a repeated part lasts to the end of its bar |
| two stems | 30 | 4 | a head with two stems is two notes, one with one stem is one |
| voice | 121 | 5 | a note belongs to another voice |
| voice alone | 314 | by rule | only the voice's number changes: a voice alone in its staff is voice 1 |
| staff | 247 | 242 | a note is written on the other staff; its voice stays |
| key signature | 1 | none | the signature the print has; no note changes |
| time signature | 1 | none | 3/2 for DCML's 6/4; no note changes |

## The text in short

- The English Suites follow NBA V/7 (ed. Alfred Dürr, 1979), the French Suites NBA V/8, Version B, the later of the two versions it prints (Dürr, 1980): the main text, without Dürr's additions (dotted ties, bracketed dots, small notes).
- Where this edition differs from the NBA, it rests on the manuscripts, not on other editions.
- Voices follow the print's beams, stems and rests; one beam is one voice, also across the staves. In BWV 811–817 every movement was read for this. `voice` is the voice of the notation; which note goes on to which is another question, and `line` answers it.
- Ornaments, grace notes, slurs, articulation and rests are DCML's and **have not been compared**.

The rules in full: `docs/editorial-rules.md`. What is missing or unchecked: `docs/known-gaps.md`.

## Check it yourself

```
git clone https://github.com/DCMLab/bach_en_fr_suites
python3 tools/compare.py bach_en_fr_suites
```

It compares all 56,314 notes with DCML's (tied notes joined, grace notes left out) by bar, onset, spelling and length; not voices, staves, rests or signatures. It must end with "0 of them not in the list; 0 listed bars without a difference". This shows that the list is complete, not that the corrections are right.

## How it was made

A program (Audiveris) read the printed editions, and a comparison of its notes with DCML's, bar by bar, showed where to look. The scans were then read by Claude (an AI model by Anthropic). The editor decided on the rules, on the places where this edition differs from the NBA, and on those marked as checked. Details, with what the method missed: `docs/methods.md`.

## Licence and credit

Editor: Kenny Chen, 2026.

[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), the same licence as DCML's, from which this is derived: attribution, no commercial use, the same licence for what you make of it. DCML's harmony labels are left out. The scans in `compare/` are not under this licence: they come from the NBA (Bärenreiter, 1980), the BGA, the Staatsbibliothek zu Berlin and Yale's Beinecke Library, and stay under their owners' terms. If you use this, please cite DCML's data report as well:

> Hentschel, J., Rammos, Y., Neuwirth, M., & Rohrmeier, M. (2025). A corpus and a modular infrastructure for the empirical study of (an)notated music. *Scientific Data*, 12(1), 685. https://doi.org/10.1038/s41597-025-04976-z
