import time

from current.config import DESK_URL
from current.transport import exchange


def call(path, data=None, status=200):
    start = time.monotonic_ns()
    received, payload = exchange(DESK_URL, '/api/' + path, data, timeout=3)
    elapsed = (time.monotonic_ns() - start) / 1_000_000
    if received != status:
        raise RuntimeError(f'{path}: HTTP {received}, 需要 {status}，{payload}')
    return payload, elapsed


def until(observe, seconds=8):
    limit = time.monotonic() + seconds
    while time.monotonic() < limit:
        seen = observe()
        if seen:
            return seen
        time.sleep(.015)
    raise RuntimeError(f'{seconds} 秒内未达到演练条件')
