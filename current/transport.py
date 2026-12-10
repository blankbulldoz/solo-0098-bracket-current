import json
from urllib.error import HTTPError
from urllib.request import Request, urlopen


def exchange(origin, path, data=None, timeout=.55):
    body = None if data is None else json.dumps(data).encode()
    request = Request(origin + path, data=body, headers={'Content-Type': 'application/json'})
    try:
        response = urlopen(request, timeout=timeout)
    except HTTPError as error:
        response = error
    with response:
        return response.status, json.load(response)
