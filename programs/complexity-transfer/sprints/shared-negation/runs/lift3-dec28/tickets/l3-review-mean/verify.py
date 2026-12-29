"""Reproduce the independent checks and the pinned law checks."""
import hashlib
import json
import os
from pathlib import Path
from subprocess import check_output, run
import sys
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'GOAL.md').is_file())
REV = 'b951727a038e543f3121502ad23d4a5438f932ac'
PARENT = HERE.parent / 'l3-linear-data'


def blob(path):
    return check_output(['git', 'show', REV + ':' + path], cwd=ROOT)


def lean(path, tmp, build=False):
    libs = Path.home() / 'Workspace/math/.lake/packages'
    env = os.environ.copy()
    env['LEAN_PATH'] = os.pathsep.join(map(str, [tmp, *libs.glob('*/.lake/build/lib/lean')]))
    output = ['-o', str(tmp / (path.stem + '.olean'))] if build else []
    run([str(Path.home() / '.elan/bin/lean'), '-j2', '--trust=0', '-DwarningAsError=true',
         '--root=' + str(path.parent), *output, str(path)], cwd=ROOT/'lean', env=env, check=True)


def main():
    record = HERE.parents[1] / 'results' / (HERE.name + '.json')
    if record.is_file():
        pin = json.loads(record.read_text())['review']['pin']
        assert pin['revision'] == REV and len(pin['files']) == 18
        for path, digest in pin['files'].items():
            assert hashlib.sha256(blob(path)).hexdigest() == digest
        print('Checked all pinned digests.', flush=True)
    run([sys.executable, '-B', str(HERE / 'check.py')], check=True)
    with TemporaryDirectory() as directory:
        tmp = Path(directory)
        lean(HERE / 'Uniform.lean', tmp, build=True)
        lean(HERE / 'Buckets.lean', tmp, build=True)
        lean(HERE / 'Criterion.lean', tmp)
        for name in ('Laws.lean', 'law_checks.py', 'controls.py'):
            path = (PARENT / name).relative_to(ROOT).as_posix()
            (tmp / name).write_bytes(blob(path))
        lean(tmp / 'Laws.lean', tmp)
        run([sys.executable, '-B', str(tmp / 'law_checks.py')], check=True)


if __name__ == '__main__':
    main()
