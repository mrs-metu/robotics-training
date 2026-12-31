#include "encoder.hpp"
#include <fstream>
#include <iomanip>
#include <iostream>
#include <mutex>
#include <string>
#include <thread>
#include <vector>

struct Sample {
    std::string sensor;
    int sequence;
    double angle_rad;
};

int main() {
    std::vector<Sample> samples;
    int count = 0;
    std::mutex mutex;

    auto record = [&](std::string name, int direction) {
        const Encoder encoder;
        for (int index = 0; index < 100; ++index) {
            const double angle = encoder.radians(direction * index);
            std::lock_guard<std::mutex> lock(mutex);
            samples.push_back({name, index, angle});
            ++count;
        }
    };

    std::thread left(record, "left", 1);
    std::thread right(record, "right", -1);
    left.join();
    right.join();
    if (count != 200 || samples.size() != 200) {
        std::cerr << "Missing samples\n";
        return 1;
    }

    std::ofstream out("cpp_angles.csv");
    out << "sensor,sequence,angle_rad\n" << std::setprecision(17);
    for (const auto& sample : samples) {
        out << sample.sensor << ',' << sample.sequence << ',' << sample.angle_rad << '\n';
    }
    out.close();
    if (!out) {
        std::cerr << "Could not write cpp_angles.csv\n";
        return 1;
    }
    std::cout << count << " samples in cpp_angles.csv\n";
}
