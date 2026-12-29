"""Reproduce the independent checks and the pinned edit and hidden-index checks."""
import hashlib
import json
import os
from pathlib import Path
from subprocess import check_output, run
import sys
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'GOAL.md').is_file())
REV = '42a097028f6d120fb27a2a6c2731abac35c61d17'
PARENT = HERE.parent / 'l3-mean-gap'


def blob(path, rev=REV):
    return check_output(['git', 'show', rev + ':' + path], cwd=ROOT)


def lean(path, tmp):
    libs = Path.home() / 'Workspace/math/.lake/packages'
    env = os.environ.copy()
    env['LEAN_PATH'] = os.pathsep.join(map(str, [tmp, *libs.glob('*/.lake/build/lib/lean')]))
    run([str(Path.home() / '.elan/bin/lean'), '-j2', '--trust=0', '-DwarningAsError=true',
         '--root=' + str(path.parent), str(path)], cwd=ROOT/'lean', env=env, check=True)


def main():
    record = HERE.parents[1] / 'results' / (HERE.name + '.json')
    if record.is_file():
        pin = json.loads(record.read_text())['review']['pin']
        assert pin['revision'] == REV and len(pin['files']) == 13
        for path, digest in pin['files'].items():
            assert hashlib.sha256(blob(path)).hexdigest() == digest
        print('Checked all pinned digests.', flush=True)
    run([sys.executable, '-B', str(HERE / 'check.py')], check=True)
    with TemporaryDirectory() as directory:
        tmp = Path(directory)
        for name in ('Extensions.lean', 'Contrast.lean'):
            lean(HERE / name, tmp)
        for name in ('Hidden.lean', 'edits.py', 'hidden.py'):
            path = (PARENT / name).relative_to(ROOT).as_posix()
            (tmp / name).write_bytes(blob(path))
        lean(tmp / 'Hidden.lean', tmp)
        for name in ('edits.py', 'hidden.py'):
            run([sys.executable, '-B', str(tmp / name)], cwd=tmp, check=True)


if __name__ == '__main__':
    main()
