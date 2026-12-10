import time


def milliseconds():
    return time.time_ns() // 1_000_000
