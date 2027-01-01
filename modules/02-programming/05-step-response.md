# 2.5 · Read a step-response plot

A motor starts at zero. At time zero we ask it to move to one radian. The target changes immediately, but the motor takes time to move. A sudden change of target is called a **step**. A graph of what the motor does afterwards is its **step response**.

This exercise uses a simple mathematical model. You can check the graph without solving a differential equation.

## Predict one point

A **time constant** describes how quickly this model responds. After one time constant the angle has covered about 63% of the distance to its final value. In the first run the time constant is 0.2 seconds. At 0.20 seconds, predict an angle close to 0.63 radians.

The graph below comes from the supplied program. Find 0.20 on the horizontal axis, move up to the curve, then read the angle on the vertical axis.

![Response with a 0.2 second time constant. The curve rises to about 0.63 radians at 0.2 seconds.](../../docs-assets/programming/response.png)

*Two calculations give almost identical answers. The dashed line lies over the solid line.*

## Make the first plot

Open a fresh terminal. Define the course path.

```console
$ export LAB="$HOME/git/robotics-training"
(no output)
```

Activate your Python environment to make NumPy, SciPy and Matplotlib available.

```console
$ source "$LAB/.venv/bin/activate"
(no output)
```

Go to the output folder from [Lesson 2.2](02-cpp-build.md). The program saves its plot in whichever folder you run it from.

```console
$ cd "$LAB/runs/programming"
(no output)
```

Run [response.py](../../examples/programming/response.py). The program prints an angle and the path to the saved image. It does not open a window. Your path can differ.

```console
$ python "$LAB/examples/programming/response.py"
At 0.20 s the angle is 0.6321 rad.
/home/ada/git/robotics-training/runs/programming/response.png
```

In VS Code choose **File → Open File** and open the printed path. Compare the axis labels, shape and angle at 0.20 seconds with the example above.

## Make the motor slower

Create a second directory to keep the first plot intact.

```console
$ mkdir -p slow
(no output)
```

Move into it. The program will use the same output filename here.

```console
$ cd slow
(no output)
```

This time `--tau 0.4` sets the time constant to 0.4 seconds. At 0.20 seconds the motor has had only **half** a time constant to move. Should the reported angle be larger or smaller?

![Slower response with a 0.4 second time constant. The curve reaches 0.63 radians at 0.4 seconds.](../../docs-assets/programming/response-slow.png)

```console
$ python "$LAB/examples/programming/response.py" --tau 0.4
At 0.20 s the angle is 0.3935 rad.
/home/ada/git/robotics-training/runs/programming/slow/response.png
```

Open both files. Read the time at which each curve reaches 0.63 rad. Beware that the vertical scales may differ. Both models approach the same final angle if you let them run long enough.

## Locate each operation

In VS Code open [response.py](../../examples/programming/response.py). Use Ctrl+F to find these names.

| Search for | What to look for |
|---|---|
| `np.linspace` | NumPy makes 101 evenly spaced times from 0 to 1 second. The first time is at index 0. There are 100 gaps of 0.01 s. |
| `solve_ivp` | SciPy starts at zero angle and computes the motion numerically. A larger time constant reduces the rate of change for the same remaining error. |
| `np.exp` | This gives a second prediction from the exact formula for this model. At time `t` the angle in radians is `1 − exp(−t / tau)`. |
| `assert_allclose` | The program compares the numerical prediction with the formula at every sample before saving a plot. |
| `ax.plot` | Matplotlib draws the two data sets. The first input is time. The second gives the angle. |
| `fig.savefig` | This writes the image to disk. |

Finish the session.

```console
$ deactivate
(no output)
```

**Checkpoint.** Why does the program use index 20 to report the angle at 0.20 s? If the same second were divided into 200 equal intervals instead, which index would you use? Locate the two places in the source that decide the sample spacing and the reported value.

---

[Module contents](README.md) · [Course overview](../../README.md)
