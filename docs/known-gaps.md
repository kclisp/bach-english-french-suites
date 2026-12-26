# Known gaps

## Never compared
- **Ornaments, grace notes, slurs, articulation, tempo marks, titles** are DCML's.
- **Rests** are DCML's, except where a correction needed one (`changes/notation.tsv`). A rest that another voice covers is hidden.
- **First endings**, where a movement has two endings, stay as DCML has them.

## Corrected, but still to confirm
- 265 places that the editor hasn't checked yet, marked in `changes/changes.tsv` (`seen`).

## Compared, but not read note by note
- Only French Suite 1 (BWV 812) was read from beginning to end against the print after the corrections. That reading left no note, length or tie to correct. In the other eleven suites, mainly the bars that a comparison had marked were read, so an error that every comparison missed is still there (`methods.md` says what they miss).

## Uncertain
- **811 Prelude, m. 20:** the alto's A3, held into beat 2, follows the NBA, though of the four copies read only Gerber's has it. It is kept because m. 2, the same bar a fourth higher, has the held note there, by the NBA's report in every source. (The upper voice of m. 20 is another matter: there this edition differs from the NBA.)
- **815 Gigue, m. 20:** a 16th and two 32nds, as in the NBA. By the commentary to Henle's edition HN 1593 almost all manuscripts have two 32nds and a 16th, as DCML has it. They have not been looked up here yet.
- **Voices:** in BWV 812 a reading found 18 more bars whose stems suggest other voices than this edition's. They are not settled. The other suites were not read for this, so expect more such places there: of everything in this edition, the voices are the least certain.

## Missing
- The second Menuet of BWV 813 and the Prelude of BWV 817 (BWV 854/1), both in the NBA's Version B; DCML does not have them. The variants BWV 814a and 815a, also in NBA V/8, are not here either.
- On the comparison page of BWV 812: Bach's own copy from bar 13 of the Gigue, Kayser's and Vogler's and Gerber's after the Sarabande, and Vogler's Allemande from the middle of bar 16. The pages exist, but were not fetched. Other copies of the suite are not shown.
- The NBA's Version A of the French Suites and the early version of the first English Suite (BWV 806a).

## What the file format can't hold
- MuseScore has four voices a staff, and one length at a time in each. 33 notes therefore stand in another MuseScore voice than their line's, two of them because this edition has five voices there. They are in `changes/notation.tsv`. In the note tables, `voice` is MuseScore's.
- The layout is MuseScore's automatic one. Where a voice was added, a rest or a head may stand too close to its neighbours (809 Allemande, m. 12: the 16th rest runs into the beam above it). The notes are not affected.
- 7 slurs are left out because one of their notes is gone or has become part of a longer note.
