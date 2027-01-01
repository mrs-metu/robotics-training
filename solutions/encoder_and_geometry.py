"""Run the reference checks with the encoder from this checkout."""
import math
from pathlib import Path
import sys

source = Path(__file__).resolve().parents[1] / "examples" / "programming" / "py" / "src"
sys.path.insert(0, str(source))
from lab_encoder import Encoder

encoder = Encoder()
for ticks, angle in [(512, math.pi / 4), (-512, -math.pi / 4)]:
    assert math.isclose(encoder.radians(ticks), angle)
encoder.resolution = 2048
for ticks, angle in [(-512, -math.pi / 2), (2048, math.tau)]:
    assert math.isclose(encoder.radians(ticks), angle)


def tip(shoulder, elbow):
    return tuple(0.2 * f(shoulder) + 0.1 * f(shoulder + elbow)
                 for f in (math.cos, math.sin))


assert math.dist(tip(0., math.pi / 2), (0.2, 0.1)) < 1e-10
assert math.dist(tip(math.pi / 2, -math.pi / 2), (0.1, 0.2)) < 1e-10
print('PASS · two encoder resolutions and two arm configurations')
