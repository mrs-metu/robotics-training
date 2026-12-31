"""Check sample identities and angles without assuming a scheduling order."""

import csv
import math
from pathlib import Path


def check(path):
    directions = {"left": 1, "right": -1}
    expected = {(sensor, i) for sensor in directions for i in range(100)}
    seen = set()
    with path.open(newline="") as stream:
        for row in csv.DictReader(stream):
            sensor, index = row["sensor"], int(row["sequence"])
            key = (sensor, index)
            if key not in expected or key in seen:
                raise ValueError(f"{path} has unexpected or duplicate sample {key}")
            target = directions[sensor] * index * math.tau / 4096
            if not math.isclose(float(row["angle_rad"]), target, rel_tol=0, abs_tol=1e-12):
                raise ValueError(f"{path} has an incorrect angle at {key}")
            seen.add(key)
    if seen != expected:
        raise ValueError(f"{path} is missing {len(expected - seen)} samples")
    print(f"{path} passed. All {len(seen)} unique sample keys and their angles verified.")


if __name__ == "__main__":
    for filename in ("cpp_angles.csv", "python_angles.csv"):
        check(Path(filename))
