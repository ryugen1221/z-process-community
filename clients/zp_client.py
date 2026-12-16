"""Minimal client for the local Z Process engine (standard library only).

    python zp_client.py tools
    python zp_client.py run-workflow builtin:high-iso-clean OUT_DIR photo1.jpg photo2.nef
"""
import json, os, sys, urllib.request
from pathlib import Path

DEFAULT = (Path(os.environ.get("LOCALAPPDATA", "~/AppData/Local")) / "ZProcessWorkstation-win-preview"
           if sys.platform == "win32" else Path("~/Library/Application Support/ZProcessWorkstation-preview"))
DATA = Path(os.environ.get("ZPROCESS_DATA_ROOT", DEFAULT)).expanduser()


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        raise ValueError("Local endpoint cannot redirect")


http = urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect())


def endpoint():
    f = DATA / 'AI' / 'endpoint.json'
    if not f.exists():
        sys.exit('引擎没在运行：先打开 Z Process（或用 ZPROCESS_DATA_ROOT 指向它的数据目录）')
    import re
    ep = json.loads(f.read_text(encoding="utf-8"))
    if not re.fullmatch(r"http://127[.]0[.]0[.]1:[0-9]{1,5}", ep["url"]):
        raise ValueError("Expected a local workstation endpoint")
    return ep


def call(path, body=None):
    ep = endpoint()
    req = urllib.request.Request(ep['url'] + path, data=None if body is None else json.dumps(body).encode(),
                                 headers={'X-Session-Token': ep['token'], 'Content-Type': 'application/json'})
    with http.open(req, timeout=600) as r:
        return json.loads(r.read())


def tool(name, **args):
    return call('/api/tools/run', {'tool': name, 'args': args})


if __name__ == '__main__':
    cmd = sys.argv[1:] or ['tools']
    if cmd[0] == 'tools':
        listing = call('/api/tools')
        for t in listing['tools']:
            print(f"{t['name']:<20} {t['title']}")
        print('steps:', ', '.join(s['name'] for s in listing['steps']))
    elif cmd[0] == 'run-workflow':
        template, out, *inputs = cmd[1:]
        print(json.dumps(tool('workflow.run', template=template, output_folder=str(Path(out).resolve()),
                              inputs=[str(Path(p).resolve()) for p in inputs]), ensure_ascii=False, indent=2))
