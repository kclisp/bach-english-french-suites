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

   Most disagreements were errors of the optical reading, so these figures only say how well it could show where to look (shares of DCML's notes, before any correction from this comparison):

   | | same pitch in the bar | same pitch and onset |
   |---|---|---|
   | NBA V/8, Version B (without 812 Menuett I, which it couldn't read) | 95.5% | 87.4% |
   | NBA V/7 | 93.6% | 88.9% |
   | BGA (English Suites) | 59.8% | 43.5% |
3. **Rhythm.** Onsets and lengths were compared in the bars it had read well.
4. **Ties and doubled heads.** The printed heads of each pitch were counted in every bar read well (1,339 French and 2,217 English bars), and ties and doubled heads were listed.
5. **Staves and voices.** The staff of each note, and each beam, were compared with DCML's voices. In BWV 811–817 every movement was then read for its voices and lines, with programs that listed the bars to look at (beams, stems, rests and ties that contradict a voice's number). The rule for a voice alone in its staff was applied by a program; every bar it changed was read in the print.
6. **Other transcriptions** found on the web showed further places to look. They are never the reason for a change.

## Reading them
- A marked bar was read in the scan, mostly at 600 dpi. A changed note, length or tie went in when two separate readings by Claude agreed, or when the editor had read it in the print. A few rest on one reading and are still marked `not yet`. Bars the optical reading had garbled or could not match were read too.
- The moves to the other staff (kind `staff`) rest largely on programs. Of the 564 notes moved in the English Suites, 306 were moved because the optical reading and a second test, for ink at that place on the staff, agreed; 258 were read by Claude. In the French Suites the first 126 come from the optical reading alone. Most of these places are still to confirm.
- Claude is an AI model by Anthropic. The editor decided on the rules, on the places where this edition differs from the NBA, and on those marked as checked.
- At the departures and some other places the manuscripts were read in the libraries' scans: `manuscripts/`. Only these places were read, not the whole manuscripts.

## What the optical comparison misses
A test on places found in another way: of 184 changes, 128 (70%) lie in bars that the pitch or the rhythm comparison marks. Of the 56 it missed, 21 are copies of a note or changes of voice, 11 ties, 8 wrong pitches and 1 a length; 15 lie in bars it had read badly. Step 4 was added for the ties and the doubled heads. The rhythm comparison was tested in the same way: of 43 bars of the French Suites whose rhythm had been corrected before it was made, it marks 34 (79%).

One error of this kind was found only when French Suite 1 was laid beside the print bar by bar: a note struck twice in the print was taken for a tie the program had missed (812 Allemande, m. 4). Step 4 was then done again for all suites by counting heads.

## Making the files
Only bars where the text, a voice or a staff changes were written anew in DCML's MuseScore files; all others are as DCML has them, without the harmony labels. The MusicXML files were exported by MuseScore 4.7.3.

Checks, over all 89 movements:
- the MuseScore files read back by a second program, note by note, against the corrected text: the same;
- the MusicXML files, that is, what MuseScore itself reads, against the corrected text: the same;
- the program that makes the note tables, run on DCML's own files, gives DCML's own tables cell for cell, 89 of 89;
- the list of changes against both sets of tables: complete (`tools/compare.py`).
