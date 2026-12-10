import logging
import time

from . import bell, mirror
from .config import DESK_URL, POOL
from .transport import exchange


def follow():
    while True:
        try:
            status, data = exchange(DESK_URL, f'/journal?after={mirror.offset()}&limit=128', timeout=1.5)
            if status != 200:
                raise OSError(f'journal HTTP {status}')
            if data['entries']:
                mirror.apply(data['entries'])
                continue
        except (OSError, ValueError) as error:
            logging.warning('日志读取暂缓: %s', error)
            time.sleep(.25)
        try:
            bell.wait(POOL)
        except OSError:
            time.sleep(.20)
