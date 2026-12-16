"""Build the sample pack without the workstation source tree."""
import hashlib
import json
import py_compile
import sys
import tempfile
import zipfile
from pathlib import Path


def build():
    if sys.implementation.name != "cpython" or sys.version_info[:2] not in [(3, 10), (3, 13)]:
        sys.exit("Use CPython 3.10 for macOS or 3.13 for Windows x64.")
    here = Path(__file__).resolve().parent
    meta = json.loads((here / "module.json").read_text(encoding="utf-8"))
    if sys.version_info.minor == 13:
        meta.update(platform="windows-x64", python_abi="cp313")
    name = meta["subject"]["entry"]
    if not name.isidentifier():
        sys.exit("Expected one Python module name")
    src = here / "python" / (name + ".py")
    entry = "python/" + name + ".pyc"
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "step.pyc"
        py_compile.compile(str(src), cfile=str(out), dfile="python/" + src.name,
                           doraise=True, invalidation_mode=py_compile.PycInvalidationMode.CHECKED_HASH)
        payload = out.read_bytes()
    meta["files"] = {entry: hashlib.sha256(payload).hexdigest()}
    dest = here / ("hello-windows-x64.zpm" if "platform" in meta else "hello-mac.zpm")
    with zipfile.ZipFile(dest, "w") as z:
        z.writestr("module.json", json.dumps(meta, ensure_ascii=False).encode("utf-8"))
        z.writestr(entry, payload)
    print(dest.name, hashlib.sha256(dest.read_bytes()).hexdigest())


if __name__ == "__main__":
    build()
