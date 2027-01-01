#include "encoder.hpp"
#include <iostream>

void on_copy(Encoder item) {
    item.set_resolution(2048);
}

void on_original(Encoder& item) {
    item.set_resolution(2048);
}

void optional(Encoder* item) {
    if (item == nullptr) {
        std::cout << "no encoder\n";
        return;
    }
    item->set_resolution(1024);
}

int main() {
    Encoder left;
    on_copy(left);
    std::cout << left.resolution() << '\n';
    on_original(left);
    std::cout << left.resolution() << '\n';
    optional(&left);
    std::cout << left.resolution() << '\n';
    optional(nullptr);
}
