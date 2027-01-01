"""Compare fast.csv and slow.csv from the FR3 joint 1 experiment."""
import argparse
import csv
import math
from pathlib import Path


def compare(path):
    start = ramp = measured = None
    peak = 0.0
    with path.open(newline="") as stream:
        rows = csv.DictReader(stream)
        if rows.fieldnames != ["elapsed_s", "command", "measured", "error"]:
            raise ValueError("expected a CSV file written by track.py")
        for row in rows:
            t = float(row["elapsed_s"])
            reference = float(row["command"])
            position = float(row["measured"])
            error = float(row["error"])
            if not all(math.isfinite(value) for value in (t, reference, position, error)):
                raise ValueError(f"invalid number on line {rows.line_num}")
            peak = max(peak, abs(error))
            if start is None and reference > 0:
                start = t
            if start is not None:
                if ramp is None and reference >= 0.14999:
                    ramp = t - start
                if measured is None and position >= 0.135:
                    measured = t - start
    if start is None:
        raise ValueError("no positive reference recorded. Send the target after starting track.py.")
    if ramp is None or measured is None:
        raise ValueError("the reference or measurement did not reach its threshold. Record for longer.")
    print(f"{path.stem}  ramp {ramp:.3f} s  90% measured {measured:.3f} s  peak error {peak:.5f} rad")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="directory holding both recordings")
    args = parser.parse_args()
    for name in ("fast.csv", "slow.csv"):
        path = args.directory / name
        try:
            compare(path)
        except (OSError, ValueError, TypeError) as error:
            parser.error(f"{path}: {error}")


if __name__ == "__main__":
    main()
