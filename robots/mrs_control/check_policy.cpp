// Run with g++ -std=c++17 check_policy.cpp -o /tmp/check_policy && /tmp/check_policy
#include "policy.hpp"
#include <cassert>
#include <iostream>

int main() {
  DifferentialDrive car(0.05, 0.24, 12.);
  auto arc = car.advance(0.005, {}, {{}, 0.2, 1.});
  assert(std::abs(arc[0] - 1.6) < 1e-10 && std::abs(arc[1] - 6.4) < 1e-10);
  auto limited = car.advance(0.005, {}, {{}, 0.4, 2.});
  assert(std::abs(limited[0] - 3.) < 1e-10 && std::abs(limited[1] - 12.) < 1e-10);
  Posture posture({0.}, 0.3);
  auto q = posture.advance(0.005, {0.}, {{0.1}});
  assert(std::abs(q[0] - 0.0015) < 1e-10);
  assert(posture.advance(0.005, {-0.21}, {{0.1}}) == q);
  assert(posture.advance(0.005, {-0.21}, {{-0.1}})[0] < q[0]);
  std::cout << "PASS · wheel conversion, saturation, slew rate and tracking guard\n";
}
