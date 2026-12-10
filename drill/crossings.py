from current.errors import Fault
from current.transport import exchange
from current.config import DESK_URL
from .client import call, until


def next_crossing(band):
    current = next(x for x in call('state')[0]['routes'] if x['band'] == band)
    target = 'mist' if current['pool'] == 'reed' else 'reed'
    return call('crossings', {'band':band,'target':target})[0]


def activate(ticket):
    def attempt():
        status, payload = exchange(DESK_URL, f'/api/crossings/{ticket["id"]}/activate', {}, timeout=3)
        if status == 200:
            return payload
        if status != 409 or payload.get('code') != 'candidate_unverified':
            raise Fault(status, payload.get('code'), payload.get('message'))
        return None
    return until(attempt)


def paired():
    def compare():
        proof = call('reconcile')[0]
        return proof if all(side['matched'] for side in proof['pools']) else None
    return until(compare)
