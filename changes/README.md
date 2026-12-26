# The list of changes

`changes.tsv` has one row a note that differs from DCML's text (and one for each place where the NBA differs and our text stays: `kept`). `changes.json` has the same rows grouped by place.

| column | what |
|---|---|
| `movement`, `mc`, `mn` | DCML's name, its count of measures, the printed bar number |
| `mn_onset` | where in the measure, in whole notes |
| `staff`, `voice` | the staff the note is written on; for a change of voice, the new voice |
| `what` | `pitch`, `length`, `added`, `out` (left out), `tied` (held on, DCML strikes it again), `struck` (struck again, DCML holds it), `voice`, `staff`, `kept`, `key signature`, `time signature` |
| `note`, `length` | ours; lengths in whole notes |
| `dcml_note`, `dcml_length`, `dcml_staff`, `dcml_voice` | DCML's, where it differs |
| `kind`, `reason` | why it was changed |
| `nba` | what the NBA prints; `as ours` unless the place is a departure |
| `nba_earlier_version`, `bga` | the same for the NBA's Version A (French Suites) and the Bach-Gesellschaft edition: `as ours`, `as DCML`, `another reading`, or empty where it was not recorded |
| `copies_read` | how many manuscript copies were read at the place (`../manuscripts/`) |
| `seen` | whether the editor has checked it: `yes`, `in part`, `not yet` |

`notation.tsv` lists what the corrections did to the notation around the notes.
