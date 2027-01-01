from copy import copy
from lab_encoder import Encoder


def on_copy(item):
    local = copy(item)
    local.resolution = 2048


def on_original(item):
    item.resolution = 2048


def optional(item):
    if item is None:
        print("no encoder")
        return
    item.resolution = 1024


if __name__ == "__main__":
    left = Encoder()
    on_copy(left)
    print(left.resolution)
    on_original(left)
    print(left.resolution)
    optional(left)
    print(left.resolution)
    optional(None)
