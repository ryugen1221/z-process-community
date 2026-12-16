"""Minimal MCP stdio bridge: exposes the engine's /api/tools as MCP tools.

Register in an MCP client as:  {"command": "python3", "args": ["/path/to/zp_mcp_bridge.py"]}
Line-delimited JSON-RPC 2.0 over stdin/stdout; standard library only.
"""
import json, sys
from zp_client import call


def reply(id_, result=None, error=None):
    msg = {'jsonrpc': '2.0', 'id': id_}
    msg.update({'error': {'code': -32000, 'message': error}} if error else {'result': result})
    sys.stdout.write(json.dumps(msg, ensure_ascii=False) + '\n'); sys.stdout.flush()


def main():
    sys.stdin.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    for line in sys.stdin:
        if not line.strip():
            continue
        req = json.loads(line)
        method, id_ = req.get('method'), req.get('id')
        if id_ is None:
            continue                       # notifications
        try:
            if method == 'initialize':
                reply(id_, {'protocolVersion': '2024-11-05', 'capabilities': {'tools': {}},
                            'serverInfo': {'name': 'zprocess-local', 'version': '0.1'}})
            elif method == 'tools/list':
                tools = call('/api/tools')['tools']
                reply(id_, {'tools': [{'name': t['name'].replace('.', '_'), 'description': t['title'] + ('：' + t['summary'] if t.get('summary') else ''),
                                       'inputSchema': t['input']} for t in tools]})
            elif method == 'tools/call':
                p = req['params']
                names = {t['name'].replace('.', '_'): t['name'] for t in call('/api/tools')['tools']}
                out = call('/api/tools/run', {'tool': names[p['name']], 'args': p.get('arguments') or {}})
                reply(id_, {'content': [{'type': 'text', 'text': json.dumps(out, ensure_ascii=False)}]})
            else:
                reply(id_, error=f'unsupported method {method}')
        except Exception as exc:          # report, keep serving
            reply(id_, error=str(exc))


if __name__ == '__main__':
    main()
