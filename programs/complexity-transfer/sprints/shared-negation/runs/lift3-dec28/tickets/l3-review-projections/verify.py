"""Check the review's Lean statements with the checkout toolchain."""
import os
from pathlib import Path
import subprocess

here = Path(__file__).resolve().parent
root = next(p for p in here.parents if (p/'GOAL.md').is_file())
libs = Path.home()/'Workspace/math/.lake/packages'
env = os.environ.copy()
env['LEAN_PATH'] = os.pathsep.join(str(p) for p in libs.glob('*/.lake/build/lib/lean'))
for name in ['Boundary.lean', 'Windows.lean']:
    subprocess.run([str(Path.home()/'.elan/bin/lean'), '-j2', '--trust=0',
                    '-DwarningAsError=true', str(here/name)],
                   env=env, cwd=root/'lean', check=True)
