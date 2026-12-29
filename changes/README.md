# The list of changes

`changes.tsv` has one row per note that differs from DCML's score (and one for each place where the NBA differs and DCML's note stays: `kept`). `changes.json` has the same rows grouped by place: one bar with one kind of change. Its onsets (`at`, from the beginning of DCML's measure) and lengths are in quarters, not in whole notes.

A note held over the bar line is listed only where it begins, so a later bar can differ from DCML's without a row of its own.

| column | what |
|---|---|
| `movement`, `mc`, `mn` | DCML's name, its count of measures, the printed bar number |
| `mn_onset` | where in the measure, in whole notes: 3/4 is beat 4 in 4/4 |
| `staff`, `voice` | the staff the note is written on; for a change of voice, the new voice and its staff, even where the note is written on the other one |
| `what` | `pitch`, `length`, `added`, `out` (left out), `tied` (held on, DCML strikes it again), `struck` (struck again, DCML holds it), `voice`, `staff`, `kept`, `key signature`, `time signature` |
| `note`, `length` | this edition's, or DCML's where the note is left out (`out`); lengths in whole notes |
| `dcml_note`, `dcml_length`, `dcml_staff`, `dcml_voice` | DCML's, where it differs |
| `kind`, `reason` | why it was changed |
| `nba` | what the NBA prints where it differs from this edition; `as ours`: no difference is known |
| `nba_earlier_version`, `bga` | the same for the NBA's Version A (French Suites) and the Bach-Gesellschaft edition: `as ours`, `as DCML`, `another reading`, or empty where it was not recorded |
| `copies_read` | how many manuscript copies were read at the place (`../manuscripts/`) |
| `seen` | checked by the editor: `yes`, `in part`, `not yet`; `rule`: the editor approved the rule and a sample of its places (kind `voice alone`) |
| `id` | the same for all rows of one place |

`notation.tsv` lists what the corrections did to the notation around the notes.
