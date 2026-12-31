"""Convert signed encoder counts to radians."""

from math import tau


class Encoder:
    def __init__(self, counts=4096):
        self.resolution = counts

    @property
    def resolution(self):
        return self._counts

    @resolution.setter
    def resolution(self, value):
        if value <= 0:
            raise ValueError("Resolution must be positive")
        self._counts = value

    def radians(self, ticks):
        return tau * ticks / self.resolution
