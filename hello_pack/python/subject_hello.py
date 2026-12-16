"""Minimal subject pack. The core calls register(api) once at start-up."""
import numpy as np


def register(api):
    def warm(rgb, args):                       # post step: float RGB 0..1 in, same out
        k = float(args.get('amount', .1))
        out = np.asarray(rgb, np.float32).copy()
        out[..., 0] *= 1 + k; out[..., 2] *= 1 - k
        return np.clip(out, 0, 1)
    api.step('hello.warm', '示例暖调', fn=warm, schema={'amount': '0..0.5'}, summary='把红色略提、蓝色略压')
    api.tool({'name': 'hello.ping', 'title': '示例：连通检查', 'input': {'type': 'object', 'properties': {}}},
             lambda args: {'pong': True})
    api.get('/api/hello', lambda h, path, query: h.response({'hello': 'workstation'}))
