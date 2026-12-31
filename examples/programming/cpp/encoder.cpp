#include "encoder.hpp"
#include <stdexcept>

Encoder::Encoder(int counts) {
    set_resolution(counts);
}

void Encoder::set_resolution(int counts) {
    if (counts <= 0) {
        throw std::invalid_argument("Resolution must be positive");
    }
    counts_ = counts;
}

double Encoder::radians(int ticks) const {
    constexpr double radians_per_turn = 6.283185307179586;
    return radians_per_turn * ticks / counts_;
}
