from math import tau


class Encoder:
    def __init__(self, counts):
        self.set_resolution(counts)

    def set_resolution(self, counts):
        if counts <= 0:
            raise ValueError("Bad resolution")
        self._counts = counts

    def resolution(self):
        return self._counts

    def radians(self, ticks):
        return tau * ticks / self._counts


if __name__ == "__main__":
    left = Encoder(2048)
    right = Encoder(4096)
    print(left.resolution())
    print(round(left.radians(1024), 4))
    print(round(right.radians(1024), 4))
