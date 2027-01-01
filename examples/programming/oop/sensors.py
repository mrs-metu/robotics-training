class Sensor:
    def read(self):
        return 1024


class ReversedSensor(Sensor):
    def read(self):
        return -super().read()


def display(sensor):
    print(sensor.read(), "ticks")


if __name__ == "__main__":
    left = Sensor()
    right = ReversedSensor()
    display(left)
    display(right)
