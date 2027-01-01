# 2.4a · Give two sensors the same interface

The code that displays a wheel reading should be able to ask a sensor for an answer without knowing how that sensor works. For this exercise a reading is a signed number of ticks. Our first sensor always reports 1,024. Our second represents a sensor installed in the opposite direction.

An **interface** is the set of operations a caller can rely on. Here it consists of one operation called `read`. A new class can inherit an existing operation and replace its behavior. This replacement is called an **override**.

## Try the idea in Python

Open a fresh Ubuntu terminal.

```console
$ cd ~/git/robotics-training/exercises/encoder
(no output)
```

Create `sensors.py` in this directory. This example uses only Python's built-in features.

```python
class Sensor:
    def read(self):
        return 1024

class ReversedSensor(Sensor):
    def read(self):
        return -super().read()

def display(sensor):
    print(sensor.read(), "ticks")

left = Sensor()
right = ReversedSensor()
display(left)
display(right)
```

`ReversedSensor(Sensor)` names the class that the new sensor inherits from. `super().read()` asks for the original reading. The minus sign reverses it. Notice that `display` has no instruction for choosing a direction.

```console
$ python3 sensors.py
1024 ticks
-1024 ticks
```

Replace the value `1024` with `512` and run the file again. Predict why **both** results change. Then try replacing the entire expression `-super().read()` with `0`, as if the second sensor had stopped reporting motion.

## Make the same choice in C++

Create `sensors.cpp` alongside the Python file. Here the common class specifies that every sensor must provide a reading. Two concrete classes implement that promise.

```cpp
#include <iostream>

class Sensor {
public:
    virtual ~Sensor() = default;
    virtual int read() const = 0;
};

class FixedSensor : public Sensor {
public:
    int read() const override { return 1024; }
};

class ReversedSensor : public Sensor {
public:
    int read() const override { return -1024; }
};

void display(const Sensor& sensor) {
    std::cout << sensor.read() << " ticks\n";
}

int main() {
    FixedSensor left;
    ReversedSensor right;
    display(left);
    display(right);
}
```

Follow the call `display(right)` from bottom to top.

1. `: public Sensor` tells C++ that `ReversedSensor` is a kind of `Sensor`. A function expecting a reference to a sensor can accept it.
2. `virtual` lets C++ select the method of the actual object at run time. `= 0` in this declaration means a concrete sensor must supply the method. It does **not** mean a reading of zero.
3. `override` tells the compiler to check that the replacement matches the declared operation. The trailing `const` is part of that match.
4. `~Sensor` is the destructor, the cleanup operation for a sensor. Declaring it virtual allows the appropriate cleanup if a derived object is ever destroyed through a base-class pointer. `= default` uses the compiler's usual implementation.

Build the program into your exercise folder's `build` subdirectory.

```console
$ g++ -std=c++17 sensors.cpp -o build/sensors
(no output)
```

Compare the two readings with the first Python run.

```console
$ ./build/sensors
1024 ticks
-1024 ticks
```

**Try a failure.** Remove `const` from just the reversed sensor's method and compile again. Look for the word `override` in the error. Restore `const` and rebuild. Why is a compiler warning or error useful here?

**Checkpoint.** Add a third sensor that always returns zero. Call `display` with your new object in each language. Show that neither implementation of `display` changed. Later a simulated sensor and a hardware sensor can offer the same operation while obtaining measurements in different ways.

---

[Module contents](README.md) · [Course overview](../../README.md)
