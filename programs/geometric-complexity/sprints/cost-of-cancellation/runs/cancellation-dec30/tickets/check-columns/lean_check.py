"""Check the four connected modules without adding build products to the tree."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
from os import environ, pathsep

ticket = Path(__file__).resolve().parent
root = ticket.parents[7]
lean = Path.home()/".elan/bin/lean"
libs = [str(p.resolve()) for p in (root.parent/"math/.lake/packages").glob("*/.lake/build/lib/lean")]
with TemporaryDirectory() as tmp:
    env = dict(environ, LEAN_PATH=pathsep.join([tmp, *libs]))
    for name in ("Branches", "Ranks", "Estimate", "Columns"):
        cmd = [lean, "-j2", "--trust=0", "-DwarningAsError=true", "--root="+str(ticket)]
        if name != "Columns":
            cmd += ["-o", Path(tmp)/(name+".olean")]
        run([*cmd, ticket/(name+".lean")], env=env, cwd=root/"lean", check=True)
