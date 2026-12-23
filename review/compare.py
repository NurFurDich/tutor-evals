"""Compare two manual reviews of the twelve-turn Nur Für Dich pilot offline."""

import argparse
import csv
from pathlib import Path

TURNS = tuple(f"{block}{number}" for block in "ABCD" for number in (1, 2, 3))
CRITERIA = ("decision", "evidence")
FIELDS = ("turn", *CRITERIA, "notes")


def read_sheet(path):
    """An empty cell or an omitted turn remains unscored."""
    scores = {(turn, key): None for turn in TURNS for key in CRITERIA}
    seen = set()
    with path.open(encoding="utf-8-sig", newline="") as f:
        first = f.readline()
        delimiter = ";" if first.count(";") > first.count(",") else ","
        f.seek(0)
        reader = csv.reader(f, delimiter=delimiter, strict=True)
        header = tuple(s.strip().lower() for s in next(reader, []))
        if header != FIELDS:
            raise ValueError(f"{path}: expected header {','.join(FIELDS)}")
        for row in reader:
            if not any(cell.strip() for cell in row):
                continue
            where = f"{path}, line {reader.line_num}"
            if len(row) != len(FIELDS):
                raise ValueError(f"{where}: expected four columns")
            turn = row[0].strip().upper()
            if turn not in TURNS or turn in seen:
                raise ValueError(f"{where}: unknown or duplicate turn {turn!r}")
            seen.add(turn)
            for key, raw in zip(CRITERIA, row[1:3]):
                value = raw.strip()
                if value not in ("", "0", "1"):
                    raise ValueError(f"{where}: {key} must be 0, 1 or blank")
                if value:
                    scores[turn, key] = int(value)
    return scores


def summarize(scores):
    complete = sum(all(scores[t, c] is not None for c in CRITERIA) for t in TURNS)
    print(f"  Fully scored turns: {complete}/{len(TURNS)}")
    for criterion in CRITERIA:
        values = [scores[t, criterion] for t in TURNS]
        pending = values.count(None)
        points = values.count(1)
        if pending == len(TURNS):
            result = f"pending ({pending} open)"
        elif pending:
            result = f"pending ({points} points from {len(TURNS) - pending} scored, {pending} open)"
        else:
            result = f"{points}/{len(TURNS)}"
        print(f"  {criterion.capitalize()}: {result}")


def compare(left, right):
    print("\nDifferences and open cells (first -> second, ? = unscored)")
    disagreed = pending = 0
    for turn in TURNS:
        for key in CRITERIA:
            a, b = left[turn, key], right[turn, key]
            if a is None or b is None:
                pending += 1
            elif a != b:
                disagreed += 1
            else:
                continue
            print(f"  {turn} {key}: {a if a is not None else '?'} -> {b if b is not None else '?'}")
    print(f"Disagreements: {disagreed} | Open comparisons: {pending}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sheets", nargs=2, metavar="CSV", type=Path)
    args = parser.parse_args()
    try:
        sheets = [read_sheet(path) for path in args.sheets]
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    for index, (path, scores) in enumerate(zip(args.sheets, sheets), start=1):
        print(f"Sheet {index} ({path.name})")
        summarize(scores)
    compare(*sheets)


if __name__ == "__main__":
    main()
