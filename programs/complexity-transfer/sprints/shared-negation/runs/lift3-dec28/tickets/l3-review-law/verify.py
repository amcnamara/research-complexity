"""Reproduce the independent checks and the pinned veto checks."""
import hashlib
import json
import os
from pathlib import Path
from subprocess import check_output, run
import sys
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'GOAL.md').is_file())
REV = 'f66132a6eb37430e34608bad61d558f500c8b1bb'
LIST_REV = 'd3a03ce53bd6691a4a8c20d8978f86806d342fd7'
PARENT = HERE.parent / 'l3-weak-guards'


def blob(path, rev=REV):
    return check_output(['git', 'show', rev + ':' + path], cwd=ROOT)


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
        assert pin['revision'] == REV and len(pin['files']) == 9
        for path, digest in pin['files'].items():
            assert hashlib.sha256(blob(path)).hexdigest() == digest
        print('Checked all pinned digests.', flush=True)
    run([sys.executable, '-B', str(HERE / 'check.py')], check=True)
    with TemporaryDirectory() as directory:
        tmp = Path(directory)
        source = HERE.parent / 'l3-review-mean' / 'Uniform.lean'
        (tmp / 'Uniform.lean').write_bytes(blob(source.relative_to(ROOT).as_posix(), LIST_REV))
        lean(tmp / 'Uniform.lean', tmp, build=True)
        lean(HERE / 'HardLaws.lean', tmp)
        lean(HERE / 'Veto.lean', tmp)
        for name in ('Scores.lean', 'scores.py'):
            path = (PARENT / name).relative_to(ROOT).as_posix()
            (tmp / name).write_bytes(blob(path))
        lean(tmp / 'Scores.lean', tmp)
        run([sys.executable, '-B', str(tmp / 'scores.py')], check=True)


if __name__ == '__main__':
    main()
