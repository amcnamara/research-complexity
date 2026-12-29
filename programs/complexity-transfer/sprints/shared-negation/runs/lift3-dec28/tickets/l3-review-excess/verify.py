"""Reproduce the independent controls and the pinned physical checks."""
import hashlib
import json
import os
from pathlib import Path
from subprocess import check_output, run
import sys
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'GOAL.md').is_file())
REV = '19bde25d69ca3e17ee773ff0bf6461c13b6c589d'
PARENT = HERE.parent / 'l3-hidden-slopes'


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
        assert pin['revision'] == REV and len(pin['files']) == 17
        for path, digest in pin['files'].items():
            assert hashlib.sha256(blob(path)).hexdigest() == digest
        print('Checked all pinned digests.', flush=True)
    run([sys.executable, '-B', str(HERE / 'check.py')], check=True)
    with TemporaryDirectory() as directory:
        tmp = Path(directory)
        for name in ('Propagation.lean', 'Components.lean', 'Peeling.lean'):
            lean(HERE / name, tmp)
        for name in ('Selector.lean', 'detector.py', 'deficit.py', 'dual.py'):
            path = (PARENT / name).relative_to(ROOT).as_posix()
            (tmp / name).write_bytes(blob(path))
        lean(tmp / 'Selector.lean', tmp)
        # The separate one-hot socket experiment is outside this review.
        run([sys.executable, '-B', '-c', """
from itertools import combinations
from deficit import trials, counts
for n in (4, 5):
    trials(list(combinations(range(n), 2)), n, 4000)
trials([(0, 1), (0, 2), (1, 2)]*2, 3, 1500)
print('deficit', dict(counts))
"""], cwd=tmp, check=True)
        run([sys.executable, '-B', 'dual.py'], cwd=tmp, check=True)


if __name__ == '__main__':
    main()
