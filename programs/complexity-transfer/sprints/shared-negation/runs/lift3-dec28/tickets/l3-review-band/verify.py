"""Recheck the two independent files with the checkout's Lean toolchain."""
from pathlib import Path
import os
from subprocess import run

here = Path(__file__).resolve().parent
root = next(p for p in here.parents if (p/'GOAL.md').exists())
libs = Path.home()/'Workspace/math/.lake/packages'
env = os.environ.copy()
env['LEAN_PATH'] = os.pathsep.join(str(p) for p in libs.glob('*/.lake/build/lib/lean'))
for f in ['Marginal.lean', 'Selector.lean']:
    run([str(Path.home()/'.elan/bin/lean'), '-j2', '--trust=0', '-DwarningAsError=true',
         str(here/f)], cwd=root/'lean', check=True, env=env)
