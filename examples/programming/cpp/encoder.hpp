#pragma once

class Encoder {
public:
    explicit Encoder(int counts = 4096);
    double radians(int ticks) const;
    int resolution() const { return counts_; }
    void set_resolution(int counts);

private:
    int counts_;
};
