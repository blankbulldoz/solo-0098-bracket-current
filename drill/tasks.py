from .client import call, until


def intake(run, key, band, **changes):
    return call('intake', {'sender':run, 'key':key, 'band':band,
                           'item':f'index-{key}'} | changes)


def claim(band, duration=3000):
    return call('claim', {'band':band,'lease_ms':duration})[0]['lease']


def expect_lease(band, position, duration=3000):
    lease = until(lambda: claim(band, duration))
    if lease['id'] != position:
        raise RuntimeError(f'条带已有待处理请求，接收号 {lease["id"]} 覆盖了本次演练样本 {position}')
    return lease


def complete(lease, outcome='done', delay=0, status=200):
    return call('settle', {'token':lease['token'],'outcome':outcome,'delay_ms':delay}, status)[0]
