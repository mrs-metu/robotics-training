"""Run the encoder tests against this checkout before installing a package."""

from pathlib import Path
import sys
import unittest

if __name__ == "__main__":
    source = Path(__file__).resolve().parent / "py" / "src"
    sys.path.insert(0, str(source))
    import check_encoder

    unittest.main(module=check_encoder)
