from threading import Lock, Thread


class WheelLog:
    def __init__(self):
        self._lock = Lock()
        self._count = 0
        self._ticks = 0

    def record(self, step):
        for i in range(100):
            with self._lock:
                self._count += 1
                self._ticks += step

    def report(self):
        print(self._count, "readings")
        print(self._ticks, "ticks")


if __name__ == "__main__":
    log = WheelLog()
    left = Thread(target=log.record,
                  args=(1,))
    right = Thread(target=log.record,
                   args=(-1,))
    left.start()
    right.start()
    left.join()
    right.join()
    log.report()
