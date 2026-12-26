"""Are the changes from DCML's text all in the list?   python3 compare.py PATH_TO/bach_en_fr_suites   (DCML's repository, version 2.2; nothing but Python 3 is needed)

Reads DCML's note tables (its notes/) and ours (../notes/), joins tied notes, and compares every sounding note: bar, onset, spelling and length.
Every bar that differs must be in ../changes/changes.tsv, and every bar listed there with a changed note must differ. Staves and voices are not compared: DCML's
tables don't say where a voice is written on the other staff, and both have MuseScore's voice numbers (docs/known-gaps.md)."""
import collections, csv, glob, os, sys
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__))
SAME = {"kept", "staff", "voice", "key signature", "time signature"}      # listed, though no note changes


def table(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def notes(path):
    """The sounding notes: Counter of (bar, onset in it, name, length in quarters, bar it is held into); a tied note counts once, with its whole length."""
    rows = [r for r in table(path) if not r.get("gracenote")]    # (a movement without grace notes has no such column)
    for r in rows:
        r["at"], r["len"] = F(r.get("quarterbeats_all_endings") or r["quarterbeats"]), F(r["duration"]) * 4
    ends = collections.defaultdict(list)                         # (pitch, where it ends) -> the notes held on from there
    out = []
    for r in sorted(rows, key=lambda r: (r["at"], r["tied"] == "1")):
        into, on = r["tied"] in ("0", "-1"), r["tied"] in ("0", "1")
        held = ends[r["midi"], r["at"]]
        if into and held:
            n = held.pop(next((i for i, x in enumerate(held) if (x["staff"], x["voice"]) == (r["staff"], r["voice"])), 0))
            n["len"] += r["len"]
            n["last"] = int(r["mc"])
            n.update(staff=r["staff"], voice=r["voice"])
        else:
            n = dict(mc=int(r["mc"]), last=int(r["mc"]), on=F(r["mc_onset"]), name=r["name"], len=r["len"], staff=r["staff"], voice=r["voice"])
            out.append(n)
        if on:
            ends[r["midi"], r["at"] + r["len"]].append(n)
    return collections.Counter((n["mc"], n["on"], n["name"], n["len"], n["last"]) for n in out)


def main():
    if len(sys.argv) != 2 or not os.path.isdir(os.path.join(sys.argv[1], "notes")):
        sys.exit(__doc__)
    listed = collections.defaultdict(set)
    for r in table(os.path.join(HERE, "..", "changes", "changes.tsv")):
        listed[r["movement"], int(r["mc"])].add(r["what"])
    differ, count = {}, 0
    for path in sorted(glob.glob(os.path.join(HERE, "..", "notes", "*.notes.tsv"))):
        name = os.path.basename(path)[:-len(".notes.tsv")]
        theirs, ours = notes(os.path.join(sys.argv[1], "notes", name + ".notes.tsv")), notes(path)
        count += sum(ours.values())
        for n in (theirs - ours) + (ours - theirs):
            differ.setdefault((name, n[0]), []).append(n[1:])
    # (a tie put in or taken out is listed where the tie leads to: the note it holds may begin in the bar before)
    missing = [(name, mc) for (name, mc), ns in sorted(differ.items()) if not any((name, b) in listed for b in range(mc, max(n[-1] for n in ns) + 1))]
    empty = sorted(k for k, what in listed.items() if not what <= SAME and k not in differ)
    for k in missing:
        print("differs from DCML, not in the list:", *k, [tuple(map(str, n)) for n in differ[k]][:6])
    for k in empty:
        print("in the list, but no note differs:", *k, sorted(listed[k]))
    print(f"{count} notes; {len(differ)} bars differ from DCML's; {len(missing)} of them not in the list; {len(empty)} listed bars without a difference")
    sys.exit(bool(missing or empty))


if __name__ == "__main__":
    main()
