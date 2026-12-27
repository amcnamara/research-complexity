"""Rebuild the pinned SOURCE dependency and the extension with the repository Lean."""
from hashlib import sha256
from os import environ
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

ticket = Path(__file__).resolve().parent
root = ticket.parents[7]
pin = "c84c83f65b2f928ee26f1b5ff192483c34b193fa"
loss = ticket.parent / "tape2-source" / "Loss.lean"
expected = "a798a72de3fd4ea9b86caa35a796576d8a5e00ea5cb2c9da214258f3179cbc2b"
source = loss.read_bytes()
if sha256(source).hexdigest() != expected:
    source = run(["git", "show", f"{pin}:{loss.relative_to(root)}"], cwd=root,
                 check=True, capture_output=True).stdout
    if sha256(source).hexdigest() != expected:
        raise ValueError("wrong SOURCE revision")
with TemporaryDirectory() as tmp:
    temp = Path(tmp)
    (temp / "Loss.lean").write_bytes(source)
    checks = ("Decode.lean", "Selector.lean", "EditedGraph.lean")
    for name in checks:
        (temp / name).write_bytes((ticket / name).read_bytes())
    lean = [Path.home()/".elan/bin/lean", "--trust=0", "-j2",
            "-DwarningAsError=true", f"--root={temp}"]
    kwargs = dict(cwd=root/"lean", check=True, env={**environ, "LEAN_PATH": tmp})
    run([*lean, "-o", temp/"Loss.olean", temp/"Loss.lean"], **kwargs)
    for name in checks:
        run([*lean, temp/name], **kwargs)
