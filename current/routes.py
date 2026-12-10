from .database import transaction


def lookup(db, band):
    return dict(db.execute('SELECT * FROM routes WHERE band=?', (band,)).fetchone())


def read(band):
    with transaction() as db:
        return lookup(db, band)


def promote(db, band, pool, epoch):
    db.execute('UPDATE routes SET pool=?,epoch=? WHERE band=?', (pool, epoch, band))
