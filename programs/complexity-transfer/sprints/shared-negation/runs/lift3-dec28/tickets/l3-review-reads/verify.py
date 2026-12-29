"""Reproduce the independent checks and the two relevant pinned checks."""
import hashlib
import json
import os
from pathlib import Path
from subprocess import check_output, run
import sys
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'GOAL.md').is_file())
REV = 'ca6ac5be4f03fc6d57d92044363f26241c8da4f8'
PARENT = HERE.parent / 'l3-two-uses'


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
        assert pin['revision'] == REV and len(pin['files']) == 10
        for path, digest in pin['files'].items():
            assert hashlib.sha256(blob(path)).hexdigest() == digest
        print('Checked all pinned digests.', flush=True)
    for name in ('overlap.py', 'tables.py'):
        run([sys.executable, '-B', str(HERE / name)], check=True)
    lean(HERE / 'Pieces.lean')
    with TemporaryDirectory() as tmp:
        for name in ('Splice.lean', 'controls.py'):
            path = (PARENT / name).relative_to(ROOT).as_posix()
            (Path(tmp) / name).write_bytes(blob(path))
        run([sys.executable, '-B', '-c',
             'import controls; controls.good_blocks(); controls.splice()'], cwd=tmp, check=True)
        lean(Path(tmp) / 'Splice.lean')


if __name__ == '__main__':
    main()
