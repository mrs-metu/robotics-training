#include "encoder.hpp"
#include <iostream>

double read(const Encoder& encoder, int ticks) {
    return encoder.radians(ticks);
}

int main() {
    Encoder encoder;
    std::cout << read(encoder, 1024) << " rad\n";
}
