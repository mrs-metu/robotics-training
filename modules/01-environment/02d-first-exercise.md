# 1.2.4 · Make one change on your exercise branch

An **encoder** is a sensor that measures rotation. Our example wheel reports 4,096 counts for one complete turn. You will add a small test to the course. You only need to understand one pair of numbers today. Module 2 explains the Python program behind them.

## Predict the answer

How much of a turn is 512 counts? Divide 512 by 4,096 to get one eighth. A full turn is 2π **radians**, so the answer in radians is π/4. In Python `math.pi` represents π and `/` means division.

## Check your starting point

Start in the folder that holds the encoder test.

```console
$ cd ~/git/robotics_tutorials/examples/programming
(no output)
```

```console
$ git status --short --branch
## exercise/ada
```

Stop if you are on `main` or see unrelated changes. Return to [the branch instructions](02a-clone-the-course.md). In VS Code open **examples → programming → check_encoder.py** in the course folder.

## Observe a passing test

A **test** compares a measurement with the result you expect. [test_local.py](../../examples/programming/test_local.py) runs the tests in [check_encoder.py](../../examples/programming/check_encoder.py) against the Python code in `py/src`. This lets you try the code before installing the package in Module 2.

```console
$ python3 test_local.py
...
----------------------------------------------------------------------
Ran 3 tests in 0.000s

OK
```

The three dots here are actual test output, one per passing test. The elapsed time varies.

## Make the test fail on purpose

In the editor search for `(1024, math.pi / 2)`. The first number is the input in counts. The second value is the expected angle in radians. Immediately after `(0, 0),` insert the following **inside the list on the same line**. Keep both the comma and the existing 1,024-count case.

```python
(512, math.pi / 2),
```

This deliberately says that an eighth of a turn equals a quarter of a turn. Save and rerun the test with **↑** and **Enter**.

```console
$ python3 test_local.py
…
FAIL: test_signed_angles … (ticks=512)
…
FAILED (failures=1)
```

Find the input that failed. Change only the new pair to `(512, math.pi / 4),` and save. Predict the number of tests.

```console
$ python3 test_local.py
...
----------------------------------------------------------------------
Ran 3 tests in 0.000s

OK
```

The count is still three because you added one example inside an existing test.

## Commit just that change

Inspect the difference in the same terminal. The plus line should contain your new case. If unrelated lines changed, inspect them before continuing.

```console
$ git diff check_encoder.py
…
-        for ticks, expected in [(0, 0), (1024, math.pi / 2),
+        for ticks, expected in [(0, 0), (512, math.pi / 4), (1024, math.pi / 2),
…
```

If Git opens a scrolling view, press **q** to return to the prompt.

The practice repository had its own author settings. Set yours once in this course repository. Replace the example values. Use a [GitHub privacy email](https://docs.github.com/en/account-and-profile/how-tos/email-preferences/setting-your-commit-email-address) if you intend to publish and wish to keep your address private.

```console
$ git config user.name "Ada Student"
(no output)
```

```console
$ git config user.email "ada@example.org"
(no output)
```

```console
$ git add check_encoder.py
(no output)
```

```console
$ git diff --cached --stat
 examples/programming/check_encoder.py | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

```console
$ git commit -m "Check the encoder at one eighth of a turn"
[exercise/ada 5ab3e12] Check the encoder at one eighth of a turn
 1 file changed, 1 insertion(+), 1 deletion(-)
```

```console
$ gstat
robotics_tutorials: exercise/ada  clean  no upstream
```

**Checkpoint.** You changed a test, saw it detect a wrong prediction and saved a passing version locally. Find the saved message in Git's history. Explain why nobody else has received your change.

---

[Module contents](README.md) · [Course overview](../../README.md)
