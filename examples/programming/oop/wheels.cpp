#include <iostream>
#include <mutex>
#include <thread>

class WheelLog {
    std::mutex lock_;
    int count_ = 0;
    int ticks_ = 0;

public:
    void record(int step) {
        for (int i = 0; i < 100; ++i) {
            std::lock_guard guard(lock_);
            ++count_;
            ticks_ += step;
        }
    }

    void report() const {
        std::cout << count_ << " readings\n";
        std::cout << ticks_ << " ticks\n";
    }
};

int main() {
    WheelLog log;
    std::thread left(&WheelLog::record,
                     &log, 1);
    std::thread right(&WheelLog::record,
                      &log, -1);
    left.join();
    right.join();
    log.report();
}
