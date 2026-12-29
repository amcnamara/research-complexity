"""Reproduce the independent checks and the pinned control checks."""
import hashlib
import json
import os
import runpy
from pathlib import Path
from subprocess import check_output, run
import sys
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'GOAL.md').is_file())
REV = '048c645543e3139364f836c8bb047f89fa86f63c'
PARENT = HERE.parent / 'l3-late-corrections'


def blob(path):
    return check_output(['git', 'show', REV + ':' + path], cwd=ROOT)


def lean(path):
    libs = Path.home() / 'Workspace/math/.lake/packages'
    env = os.environ.copy()
    env['LEAN_PATH'] = os.pathsep.join(str(p) for p in libs.glob('*/.lake/build/lib/lean'))
    run([str(Path.home() / '.elan/bin/lean'), '-j2', '--trust=0', '-DwarningAsError=true',
         str(path)], cwd=ROOT/'lean', env=env, check=True)


def main():
    record = HERE.parents[1] / 'results' / (HERE.name + '.json')
    if record.is_file():
        pin = json.loads(record.read_text())['review']['pin']
        assert pin['revision'] == REV and len(pin['files']) == 15
        for path, digest in pin['files'].items():
            assert hashlib.sha256(blob(path)).hexdigest() == digest
        print('Checked all pinned digests.', flush=True)
    run([sys.executable, '-B', str(HERE / 'check.py')], check=True)
    lean(HERE / 'Thinning.lean')
    with TemporaryDirectory() as tmp:
        for name in ('Controls.lean', 'controls.py'):
            path = (PARENT / name).relative_to(ROOT).as_posix()
            (Path(tmp) / name).write_bytes(blob(path))
        lean(Path(tmp) / 'Controls.lean')
        tests = runpy.run_path(str(Path(tmp) / 'controls.py'))
        for name, expected in [('switches', 128), ('replicas', 1879)]:
            got = tests[name]()
            assert got == expected
            print('Pinned', name, got)


if __name__ == '__main__':
    main()
