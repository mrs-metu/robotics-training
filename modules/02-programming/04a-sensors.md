# 2.4.1 · Give two sensors the same interface

A robot has a left sensor and a right sensor. Both read 1,024 ticks, but the right one is mounted in reverse. You want to correct the sign while keeping the same display function.

## Find the one method that changes

An **interface** describes the operations a caller can rely on. Here the display asks any sensor for a reading through `read()`. The base class `Sensor` supplies a positive reading. The derived class `ReversedSensor` inherits from it and **overrides** that method to reverse the sign.

Read both files. Follow the call `display(right)` from the bottom of the program up to the method that supplies the reading.

[Python · sensors.py](../../examples/programming/oop/sensors.py) · [C++ · sensors.cpp](../../examples/programming/oop/sensors.cpp)

<!-- compare: examples/programming/oop/sensors.py | examples/programming/oop/sensors.cpp -->

| Operation | Python | C++ |
|---|---|---|
| Inherit from the original class | `class ReversedSensor(Sensor)` | `class ReversedSensor : public Sensor` |
| Ask the base class for its reading | `super().read()` | `Sensor::read()` |
| Replace the reading operation | Define `read` in the derived class | Declare `read() const override` |
| Use the sensor in a function | `display(sensor)` | `display(const Sensor& sensor)` |

This is **polymorphism**. The same expression, `sensor.read()`, produces behavior that depends on the object passed in.

- In Python, the call looks up `read` on the supplied object.
- In C++, `virtual` enables that choice at run time through the base-class reference. The `&` in `display` preserves the actual object. Passing a derived object by value as `Sensor` would copy only its base part.
- The compiler checks that a method marked `override` matches a base method. The final `const` is part of that match.
- `~Sensor` is the C++ destructor. Making it virtual permits the correct cleanup if a derived object is destroyed through a base pointer. `= default` requests the compiler's usual implementation.

## Check both directions

```console
$ cd ~/git/robotics_tutorials/examples/programming/oop
(no output)
```

```console
$ python3 sensors.py
1024 ticks
-1024 ticks
```

```console
$ mkdir -p build
(no output)
```

```console
$ g++ -std=c++17 sensors.cpp -o build/sensors
(no output)
```

```console
$ ./build/sensors
1024 ticks
-1024 ticks
```

## Exercise 1 · Change the base reading

In both files, change the base class reading from 1,024 to 512. Leave the derived class unchanged. Predict both signs. Save and run the Python program.

```console
$ python3 sensors.py
512 ticks
-512 ticks
```

Rebuild and check C++.

```console
$ g++ -std=c++17 sensors.cpp -o build/sensors
(no output)
```

```console
$ ./build/sensors
512 ticks
-512 ticks
```

Show the line that makes both results change when you edit one number. What would happen if the second sensor returned a fixed −1,024 instead?

## Exercise 2 · Diagnose a missing override

In Python, rename the derived method to `reed`. Run both sensors again. Why does Python now print two **positive** numbers? The original `read` is still available through inheritance.

In C++, remove the trailing `const` from only the derived method and try to build. Find the word `override` in the error. The compiler caught a mismatch before you could run it. Restore both definitions, rebuild and verify the two signs again.

## Exercise 3 · Model a stalled wheel

In each language, derive a new `StoppedSensor` from `Sensor`. Its `read` method must return zero. Create a third object and pass it to the existing `display` function. Keep the other two sensors in place.

With the 512-tick setting, the three lines should show 512, −512 and 0 ticks. Inspect your Git changes. The display function should be identical to the original. Save your working versions on your exercise branch.

**Checkpoint.** Locate the line that selects the sensor object and the line that corrects the sign. Later, a simulated sensor and a hardware sensor can expose the same interface while acquiring readings in different ways.

---

[Module contents](README.md) · [Course overview](../../README.md)
