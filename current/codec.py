import hashlib
import json

START_HASH = '0' * 64


def encode(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(',', ':'))


def extend(previous, text):
    return hashlib.sha256(bytes.fromhex(previous) + text.encode()).hexdigest()
