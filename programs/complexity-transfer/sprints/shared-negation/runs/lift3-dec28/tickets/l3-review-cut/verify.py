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
REV = '94143a0ad0f82e54083bf673324c23503ee436b6'
PARENT = HERE.parent / 'l3-active-fraction'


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
        assert pin['revision'] == REV and len(pin['files']) == 27
        for path, digest in pin['files'].items():
            assert hashlib.sha256(blob(path)).hexdigest() == digest
        print('Checked all pinned digests.', flush=True)
    run([sys.executable, '-B', str(HERE / 'check.py')], check=True)
    with TemporaryDirectory() as directory:
        tmp = Path(directory)
        for name in ('Physical.lean', 'Corners.lean'):
            lean(HERE / name, tmp)
        for name in ('Bypass.lean', 'Ranks.lean', 'bypass.py', 'ranks.py'):
            path = (PARENT / name).relative_to(ROOT).as_posix()
            (tmp / name).write_bytes(blob(path))
        for name in ('Bypass.lean', 'Ranks.lean'):
            lean(tmp / name, tmp)
        run([sys.executable, '-B', 'ranks.py'], cwd=tmp, check=True)
        # Skip the separate selection construction.
        run([sys.executable, '-B', '-c', """
from bypass import prefix_test, weighted_steps, compositions, later_gate
later_gate()
print('corners, adjustments, cuts and links',
      sum(prefix_test(b=b) for b in range(1, 4)), weighted_steps(), compositions())
"""], cwd=tmp, check=True)


if __name__ == '__main__':
    main()
