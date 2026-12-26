# Methods

## Sources
| | what | where |
|---|---|---|
| DCML | version 2.2 (commit 9cd6d36) | https://github.com/DCMLab/bach_en_fr_suites |
| NBA V/7 | the English Suites, ed. A. Dürr, 1979 | IMSLP 891863 |
| NBA V/8, Version B | the French Suites, ed. A. Dürr, 1980 | IMSLP 499964 |
| NBA V/8, Version A | | IMSLP 499963 |
| BGA | Bach-Gesellschaft edition, vol. 45/1 | |

Where each movement stands in the three NBA scans: `page-map.tsv`.

## Finding the places
1. **Optical reading.** Audiveris 5.11.0 read the prints movement by movement, in batch mode (`-batch -transcribe -export -sheets …`), without language data, with Java's memory limited to 1.7 GB. Pages it crashed on were read again from a 300- or 400-dpi image.
2. **Pitches.** Its bars were matched with DCML's by their pitches, and compared.

   | | same pitch in the bar | same pitch and onset |
   |---|---|---|
   | NBA V/8, Version B | 95.5% | 87.4% |
   | NBA V/7 | 93.6% | 88.9% |
   | BGA (English Suites) | 61.0% | 45.1% |

   These are shares of DCML's notes, before any correction from this comparison. Most of the rest are errors of the optical reading, which is why it only says where to look.
3. **Rhythm.** Onsets and lengths were compared in the bars it had read well.
4. **Ties and doubled heads.** The printed heads of each pitch were counted in every bar read well (1,339 French and 2,217 English bars), and ties and doubled heads were listed.
5. **Staves and voices.** The staff of each note, and each beam, were compared with DCML's voices.
6. **Other transcriptions** found on the web showed further places to look. They are never the reason for a change.

## Reading them
- A marked bar was read in the scan at 600 dpi. A difference became a correction only when two separate readings agreed, or when the editor had read it in the print. Bars the optical reading had garbled or could not match were read too.
- The readings were made by Claude (Anthropic's language model). The editor decided on the rules, on the departures, and on the places marked as checked.
- At the departures and some other places the manuscripts were read in the libraries' scans: `manuscripts/`. It is a selection of places, not a collation.

## What the optical comparison misses
A test on places found in another way: of 184 changes, 128 (70%) lie in bars that the pitch or the rhythm comparison marks. What it misses is mostly ties and doubled heads, hence step 4. The rhythm comparison alone marks 79% of the French bars whose rhythm had been corrected earlier.

One error of this kind was found only when French Suite 1 was read through: a note struck twice in the print was taken for a tie the program had missed (812 Allemande, m. 4). Step 4 was then done again for all suites by counting heads.

## Making the files
Only bars where the text, a voice or a staff changes were written anew in DCML's MuseScore files; all others are as DCML has them, without the harmony labels. The MusicXML files were exported by MuseScore 4.7.3.

Checks, over all 89 movements:
- the MuseScore files read back by a second program, note by note, against the corrected text: the same;
- the MusicXML files, that is, what MuseScore itself reads, against the corrected text: the same;
- the program that makes the note tables, run on DCML's own files, gives DCML's own tables cell for cell, 89 of 89;
- the list of changes against both sets of tables: complete (`tools/compare.py`).
