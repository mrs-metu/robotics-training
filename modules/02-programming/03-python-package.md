# 2.3 · Build, install and import a Python package

Inspect [pyproject.toml](../../examples/programming/py/pyproject.toml) and the [Encoder class](../../examples/programming/py/src/lab_encoder/__init__.py). Find where setuptools searches for packages. Which assignment triggers the resolution check when an encoder is created?

## Build a wheel and test it outside the source tree

```bash
source "$LAB/.venv/bin/activate"
src="$LAB/examples/programming"
out="$LAB/runs/programming"
mkdir -p "$out/dist"
cd "$src/py"
python -m build --outdir "$out/dist"
cd "$out"
python -m pip install --force-reinstall dist/lab_encoder-0.1.0-py3-none-any.whl
python -c "import lab_encoder as e; print(e.__file__); print(e.Encoder().radians(1024))"
python -m pip show lab-encoder
python "$src/check_encoder.py"
```

The distribution name for pip is `lab-encoder`. The import name is `lab_encoder`. Confirm that the wheel loads from the virtual environment’s `site-packages` and gives about 1.5708 radians. Compare the [Python tests](../../examples/programming/check_encoder.py) with the [C++ tests](../../examples/programming/cpp/check_encoder.cpp).

| Signed ticks | 0 | 1,024 | −1,024 | 4,096 |
|---|---|---|---|---|
| Expected radians | 0 | π/2 | −π/2 | 2π |

## Compare an editable installation

```bash
cd "$LAB/runs/programming"
python -m pip install -e "$LAB/examples/programming/py"
python -c "import lab_encoder; print(lab_encoder.__file__)"
```

The path should now point into `py/src/lab_encoder`. Edit the class docstring, start a fresh interpreter and inspect `lab_encoder.Encoder.__doc__`. Predict whether the same edit would appear immediately after a wheel installation.

**Try independently.** Add your two 2,048-count predictions from Lesson 2.1 to both test files. Rebuild the C++ tests, rerun both sets of checks and compare the results.

---

[Module contents](README.md) · [Course overview](../../README.md)
