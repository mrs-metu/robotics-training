#include <iostream>

class Sensor {
public:
    virtual ~Sensor() = default;

    virtual int read() const {
        return 1024;
    }
};

class ReversedSensor : public Sensor {
public:
    int read() const override {
        return -Sensor::read();
    }
};

void display(const Sensor& sensor) {
    std::cout << sensor.read() << " ticks\n";
}

int main() {
    Sensor left;
    ReversedSensor right;
    display(left);
    display(right);
}
