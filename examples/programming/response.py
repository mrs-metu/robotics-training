"""Compare numerical and analytical responses to a one-radian step."""

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp


def simulate(time_constant):
    t = np.linspace(0, 1, 101)
    solution = solve_ivp(
        lambda time, angle: (1.0 - angle) / time_constant,
        (0.0, 1.0), [0.0], t_eval=t, rtol=1e-9, atol=1e-11
    )
    if not solution.success:
        raise RuntimeError(solution.message)
    numerical = solution.y[0]
    analytical = 1 - np.exp(-t / time_constant)
    np.testing.assert_allclose(numerical, analytical, rtol=1e-8, atol=1e-10)
    print(f"At {t[20]:.2f} s the angle is {numerical[20]:.4f} rad.")

    fig, ax = plt.subplots()
    ax.plot(t, numerical, label="Numerical", linewidth=3)
    ax.plot(t, analytical, "--", label="Analytical")
    ax.set(xlabel="Time [s]", ylabel="Angle [rad]",
           title=f"Step response with a {time_constant:g} s time constant")
    ax.legend()
    fig.tight_layout()
    output = Path("response.png")
    fig.savefig(output, dpi=150)
    plt.close(fig)
    print(output.resolve())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tau", type=float, default=0.2, help="Time constant in seconds")
    args = parser.parse_args()
    if not np.isfinite(args.tau) or args.tau <= 0:
        parser.error("--tau must be finite and positive")
    simulate(args.tau)
