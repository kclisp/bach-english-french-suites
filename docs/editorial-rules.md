# Editorial rules

## Which text
1. **One edition.** The English Suites (BWV 806–811) follow NBA V/7, the French Suites (BWV 812–817) NBA V/8, Version B. V/8 prints two versions, A (earlier) and B (later). B is followed because it is the later one, and it is followed throughout: DCML's score mixes the two, and readings chosen place by place would make a text that Bach never had in that combination. So B stays also where A or the old Bach-Gesellschaft edition (BGA) may sound better.
2. **The main text only.** What Alfred Dürr, the NBA's editor, added in a distinguishable form (dotted or dashed ties, bracketed dots, small notes) is not taken. Two exceptions: his small accidentals are decided one by one, and at the ends of repeated parts rule 4 gives the length that his additions give too.
3. **Departures.** This edition differs from the NBA only where the NBA's reading is probably an error or rests on one copy against the others. That isn't automatic: 812 Allemande, m. 4, keeps such a reading. Other editions are not evidence: they were made from the same manuscripts. What counts is the manuscripts themselves, weighed by how they descend from one another. Every departure is listed with what each manuscript has (`manuscripts/departures.md`).
4. **The end of a repeated part.** The last chord lasts to the end of its bar. In the manuscripts looked up for this (at some of these ends in BWV 807, 809 and 813–817) a dotted quarter or a half stands there whatever is left of the bar, and the NBA prints the same sign in four ways (bracketed dots, full-size ties, small tied notes, rests). In BWV 808, Gavotte II, m. 16, two of the three copies read write rests; there the rests stay.

## Notes
5. A head with one stem is one note. A head with two stems is two notes, one in each voice, usually of different lengths.
6. Lengths and ties are as printed. How a length is written can still be DCML's: in the Gigue of BWV 812 an eighth tied to a 32nd, where the NBA has a dotted eighth before three 32nds. Tied notes are one note; a slur between two notes of one pitch is a tie where the print has a tie.
7. An ornament written out in notes is text; an ornament sign or a small grace note is not touched (and not checked).

## Voices and staves
8. **One beam is one voice**, also when it crosses the staves. Between beams, stems, ties and rests decide.
   - **The numbers**, as notation programs have them (BWV 811–817; the other suites still have DCML's): where two voices or their printed rests stand side by side in a staff, the one with its stems up is 1 and the one with its stems down 2; a third is 3 with stems up, 4 with stems down. A voice alone in its staff is 1, whichever way its stems point. A beam keeps one number. So a voice's number can change within a bar, and a note held over the bar line can be 1 before it and 2 after it.
   - A chord on one stem stays in one voice or in several, as DCML has it.
   - **The lines** (column `line` in the note tables of BWV 811–817) say which note goes on to which, across bars, staves and rests; the voice's number doesn't say it. Every note is in one line, and a line has one note at a time, so a chord has a line for each of its notes. A line that is silent for a bar ends. Where the print leaves it open, the nearer note is usually the next one: such places are a reading, not a fact of the print. The column is empty for grace notes and first endings. In `notes/line_links.tsv`, `joins` is a line that ends in a note of another, `splits` a line that begins from a note of another, `arpeggio` a broken chord whose held notes are one voice though they are in several lines.
9. **The staff is only where a note is drawn.** A note written on the other staff keeps its voice (in the tables in `notes`, `staff` is the voice's staff and `staff_shown` the one it is drawn on; in `changes/changes.tsv`, `staff` is the one it is drawn on).

## Bars and signatures
10. No bar line and no bar number of DCML's is changed.
11. The Courante of BWV 809 is in 3/2, not 6/4. The Courante of BWV 812 has one flat. BWV 813 keeps two flats, as in DCML, in the NBA and in the manuscripts: an older way of writing C minor, with a flat before each A♭ (the BGA has three). No note changes by this.
