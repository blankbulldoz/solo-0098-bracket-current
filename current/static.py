from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / 'web'
MEDIA = {'.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript'}


def load(route):
    if route == '/':
        route = '/index.html'
    relative = Path(route.lstrip('/'))
    if len(relative.parts) != 1 or relative.suffix not in MEDIA:
        return None
    path = ROOT / relative
    if path.is_file():
        return (MEDIA[relative.suffix] + '; charset=utf-8', path.read_bytes())
    return None
