from threading import Thread

from . import desk_api, mirror_schema, pool_api, replication, schema
from .config import POOL, POOLS, ROLE
from .http_service import serve


def main():
    if ROLE == 'desk':
        schema.initialize()
        serve(desk_api.handle, desk=True)
    elif ROLE == 'pool' and POOL in POOLS:
        mirror_schema.initialize()
        Thread(target=replication.follow, daemon=True, name='mirror-follower').start()
        serve(pool_api.handle, desk=False)
    else:
        raise SystemExit('未知的汐签服务配置')


if __name__ == '__main__':
    main()
