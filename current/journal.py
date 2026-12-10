import json

from .codec import START_HASH, encode, extend
from .database import transaction


def head(db):
    row = db.execute('SELECT seq,digest FROM journal ORDER BY seq DESC LIMIT 1').fetchone()
    return (row['seq'], row['digest']) if row else (0, START_HASH)


def append(db, event):
    position, previous = head(db)
    body = encode(event)
    db.execute('INSERT INTO journal VALUES(?,?,?)', (position + 1, body, extend(previous, body)))
    return position + 1


def page(after, limit):
    with transaction() as db:
        rows = db.execute('SELECT * FROM journal WHERE seq>? ORDER BY seq LIMIT ?', (after, limit))
        return [{'seq': row['seq'], 'event': json.loads(row['body']), 'digest': row['digest']} for row in rows]
