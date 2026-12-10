from .client import call, until
from .crossings import activate, next_crossing, paired
from .tasks import claim, complete, expect_lease, intake


def lifecycle(run):
    band = 'shelf'
    first, _ = intake(run, 'first', band)
    duplicate, _ = intake(run, 'first', band)
    bad = call('intake', {'sender':run,'key':'first','band':band,'item':'other'}, 409)[0]
    assert duplicate == {'id':first['id'], 'replay':True} and bad['code'] == 'intake_conflict'
    lease = expect_lease(band, first['id'])
    later = complete(lease, 'defer', 320)
    empty_during_defer = claim(band) is None
    retry = expect_lease(band, first['id'], 130)
    until(lambda: not call(f'job/{first["id"]}')[0]['lease_live'])
    elapsed = complete(retry, status=409)
    fresh = expect_lease(band, first['id'])
    closed = complete(fresh, 'failed')
    repeated = complete(fresh, 'failed')
    other = complete(fresh, status=409)
    job = call(f'job/{first["id"]}')[0]
    assert empty_during_defer and later['event'] is None and elapsed['code'] == 'lease_elapsed'
    assert other['code'] == 'outcome_conflict' and closed['event'] == repeated['event'] and repeated['replay']
    assert [r['outcome'] for r in job['attempts']] == ['defer',None,'failed']
    return {'intake':first, 'replay':duplicate, 'conflict':bad['code'], 'delay_hidden':empty_during_defer,
            'elapsed':elapsed['code'],'terminal':job,'repeat':repeated,'mirrors':paired()}


def old_ticket(run):
    band = 'shoal'
    old_id = intake(run, 'old', band)[0]['id']
    old = expect_lease(band, old_id, 14_000)
    first = next_crossing(band)
    competing = next_crossing(band)
    active = activate(first)
    stale = call(f'crossings/{competing["id"]}/activate', {}, 409)[0]
    current_id = intake(run, 'new', band)[0]['id']
    new = expect_lease(band, current_id)
    current = complete(new)
    previous = complete(old)
    back = activate(next_crossing(band))
    assert (old['pool'], new['pool']) == (first['origin'], first['target'])
    assert new['epoch'] == old['epoch'] + 1 and stale['code'] == 'stale_transfer'
    assert previous['epoch'] == old['epoch'] and current['epoch'] == new['epoch']
    return {'forward':active,'stale':stale['code'],'reverse':back,'old_result':previous,
            'new_result':current,'mirrors':paired()}
