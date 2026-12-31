"""A repeatable BGR image sequence and a simple red-pixel measurement."""

import numpy as np


def simulated_frame(index):
    """Move a 17 by 17 red square eight pixels per frame, then wrap."""
    frame = np.zeros((240, 320, 3), dtype=np.uint8)
    x = 20 + 8 * (index % 36)
    frame[112:129, x - 8:x + 9] = (0, 0, 255)
    return frame


def red_center_x(frame):
    """Return the mean column of all red pixels, or None for a missing target."""
    blue, green, red = frame.transpose(2, 0, 1)
    mask = (red > 160) & (green < 100) & (blue < 100)
    _, columns = np.nonzero(mask)
    return float(columns.mean()) if columns.size else None


if __name__ == "__main__":
    positions = [red_center_x(simulated_frame(i)) for i in range(37)]
    assert positions == list(range(20, 301, 8)) + [20]
    assert red_center_x(np.zeros_like(simulated_frame(0))) is None
    print("36 positions, wraparound and missing target verified.")
