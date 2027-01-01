#include <iomanip>
#include <iostream>
#include <stdexcept>

class Encoder {
public:
    explicit Encoder(int counts) {
        set_resolution(counts);
    }

    void set_resolution(int counts) {
        if (counts <= 0) {
            throw std::invalid_argument(
                "Bad resolution");
        }
        counts_ = counts;
    }

    int resolution() const {
        return counts_;
    }

    double radians(int ticks) const {
        const double tau = 6.283185307179586;
        return tau * ticks / counts_;
    }

private:
    int counts_;
};

int main() {
    Encoder left(2048);
    Encoder right(4096);
    std::cout << std::fixed
              << std::setprecision(4);
    std::cout << left.resolution() << '\n';
    std::cout << left.radians(1024) << '\n';
    std::cout << right.radians(1024) << '\n';
}
