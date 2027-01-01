#pragma once

#include <algorithm>
#include <cmath>
#include <stdexcept>
#include <vector>
#include <utility>

using Values = std::vector<double>;

struct Request {
  Values target;
  double forward = 0., yaw_rate = 0.;
};

class ControlLaw {
 public:
  virtual ~ControlLaw() = default;
  virtual Values advance(double dt, const Values& position, const Request& request) = 0;
};

// Move a joint reference at a bounded rate. Stop increasing the tracking error
// when a motor falls more than the permitted distance behind its reference.
class Posture : public ControlLaw {
  Values reference_;
  double rate_, max_lag_;

 public:
  Posture(Values home, double rate, double max_lag = 0.20)
      : reference_(std::move(home)), rate_(rate), max_lag_(max_lag) {
    if (!std::isfinite(rate) || rate <= 0. || !std::isfinite(max_lag) || max_lag <= 0.)
      throw std::invalid_argument("Bad posture limits");
  }

  Values advance(double dt, const Values& position, const Request& request) override {
    const double step = rate_ * dt;
    for (size_t i = 0; i < reference_.size(); ++i) {
      const double error = request.target.at(i) - reference_[i];
      const double lag = reference_[i] - position.at(i);
      if (std::abs(lag) >= max_lag_ && lag * error > 0.) continue;
      reference_[i] += std::clamp(error, -step, step);
    }
    return reference_;
  }
};

class DifferentialDrive : public ControlLaw {
  double radius_, track_, limit_;

 public:
  DifferentialDrive(double radius, double track, double limit)
      : radius_(radius), track_(track), limit_(limit) {
    for (double x : {radius, track, limit})
      if (!std::isfinite(x) || x <= 0.) throw std::invalid_argument("Bad drive parameters");
  }

  Values advance(double, const Values&, const Request& request) override {
    const double offset = 0.5 * track_ * request.yaw_rate;
    const double left = (request.forward - offset) / radius_;
    const double right = (request.forward + offset) / radius_;
    if (!std::isfinite(left) || !std::isfinite(right)) return {0., 0.};
    // A common scale preserves curvature when one wheel reaches the speed limit.
    const double scale = std::max({1., std::abs(left) / limit_, std::abs(right) / limit_});
    return {left / scale, right / scale};
  }
};
