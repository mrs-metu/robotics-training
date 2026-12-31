"""Write measurements only after both sensor threads have stopped."""

import csv
from threading import Lock, Thread

from lab_encoder import Encoder


def main():
    samples = []
    count = 0
    lock = Lock()

    def record(name, direction):
        nonlocal count
        encoder = Encoder()
        for index in range(100):
            angle = encoder.radians(direction * index)
            with lock:
                samples.append((name, index, angle))
                count += 1

    left = Thread(target=record, args=("left", 1))
    right = Thread(target=record, args=("right", -1))
    left.start()
    right.start()
    left.join()
    right.join()
    if count != 200 or len(samples) != 200:
        raise RuntimeError("Missing samples")

    with open("python_angles.csv", "w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["sensor", "sequence", "angle_rad"])
        writer.writerows(samples)
    print(f"{count} samples in python_angles.csv")


if __name__ == "__main__":
    main()
