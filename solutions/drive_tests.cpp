#include "../robots/mrs_control/policy.hpp"
#include <cassert>
#include <iostream>

int main() {
  DifferentialDrive baseline(0.05, 0.24, 12.);
  DifferentialDrive wide(0.05, 0.30, 12.);
  auto check = [](DifferentialDrive& car, double v, double w, double left, double right) {
    auto cmd = car.advance(0.005, {}, {{}, v, w});
    assert(std::abs(cmd.at(0) - left) < 1e-10);
    assert(std::abs(cmd.at(1) - right) < 1e-10);
  };
  check(baseline, 0.2, 1., 1.6, 6.4);
  check(baseline, 0.4, 2., 3., 12.);
  check(baseline, 0., 1., -2.4, 2.4);
  check(wide, 0., 1., -3., 3.);
  check(wide, -0.2, 0., -4., -4.);
  std::cout << "PASS · steering, scaling, track and reverse\n";
}
