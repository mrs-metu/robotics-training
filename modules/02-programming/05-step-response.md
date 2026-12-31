# 2.5 · From samples to a step-response plot

A first-order system starts at zero and receives a one-radian step. With time constant τ, the model is τ dθ/dt = 1 − θ. The analytical response is θ(t) = 1 − exp(−t/τ) radians. Predict the angle after one time constant.

The [simulation](../../examples/programming/response.py) uses NumPy to request 101 samples over one second, SciPy to integrate the differential equation and Matplotlib to compare the two curves. Read the call to `solve_ivp` and locate the initial condition, sample times and tolerances.

```bash
source "$LAB/.venv/bin/activate"
mkdir -p "$LAB/runs/programming/slow"
cd "$LAB/runs/programming"
python "$LAB/examples/programming/response.py"
```

Open `runs/programming/response.png`. For τ = 0.2 s, sample 20 at 0.20 s should be approximately **0.6321 rad**. The script checks every numerical sample against its analytical value before saving the figure.

## Double the time constant

Predict the new value at 0.20 s and when the slower system will reach 0.6321 rad. Run the second case in a separate directory so the first plot survives.

```bash
cd "$LAB/runs/programming/slow"
python "$LAB/examples/programming/response.py" --tau 0.4
deactivate
```

Compare both plots. The second response should reach about 0.3935 rad at 0.20 s and 0.6321 rad at 0.40 s. Explain why the curves within each plot still overlap. Then change the requested sample spacing and check which index now corresponds to 0.20 s.

---

[Module contents](README.md) · [Course overview](../../README.md)
