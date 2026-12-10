from concurrent.futures import ThreadPoolExecutor

from .config import POOL_URLS
from .transport import exchange


def witness(pool, fence=None):
    suffix = '' if fence is None else f'?fence={fence}'
    try:
        status, proof = exchange(POOL_URLS[pool], '/witness' + suffix)
    except (OSError, ValueError):
        return {'status': 'offline', 'pool': pool}
    if status != 200 or proof.get('pool') != pool:
        return {'status': 'offline', 'pool': pool}
    return proof


def both(fence):
    with ThreadPoolExecutor(max_workers=2) as workers:
        return list(workers.map(lambda pool: witness(pool, fence), POOL_URLS))
