#include "encoder.hpp"
#include <cmath>
#include <iostream>
#include <stdexcept>
#include <string>

void check_angle(const Encoder& encoder, int ticks, double expected) {
    const double measured = encoder.radians(ticks);
    if (!std::isfinite(measured) || std::abs(measured - expected) > 1e-12) {
        throw std::runtime_error("Incorrect angle at " + std::to_string(ticks) + " ticks");
    }
}

int main() {
    const double pi = std::acos(-1.0);
    Encoder left, right;
    check_angle(left, 0, 0.0);
    check_angle(left, 1024, pi / 2);
    check_angle(left, -1024, -pi / 2);
    check_angle(left, 4096, 2 * pi);
    left.set_resolution(2048);
    check_angle(left, 1024, pi);
    check_angle(right, 1024, pi / 2);

    for (int invalid : {0, -1}) {
        try {
            left.set_resolution(invalid);
            throw std::runtime_error("Accepted a nonpositive resolution");
        } catch (const std::invalid_argument&) {
            check_angle(left, 1024, pi);
        }
    }
    std::cout << "Angle, calibration and input checks passed.\n";
}
