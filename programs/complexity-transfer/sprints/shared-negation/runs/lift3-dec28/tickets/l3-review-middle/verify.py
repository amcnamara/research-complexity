"""Replay only the files used by the middle-weight review, from this checkout."""
from hashlib import sha256
import json
import os
from pathlib import Path
from subprocess import check_output, run
import sys
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'GOAL.md').is_file())
REV = 'adc74c64a55af2b82e0eced3c945867b1d66b938'
PARENT = HERE.parent / 'l3-joined-weights'
EARLIER = HERE.parent / 'l3-review-independent'


def blob(path):
    return check_output(['git', 'show', REV + ':' + str(path)], cwd=ROOT)


def lean(path, tmp, export=False):
    home = Path.home()
    libs = home / 'Workspace/math/.lake/packages'
    env = os.environ.copy()
    env['LEAN_PATH'] = os.pathsep.join(map(str, [tmp, *libs.glob('*/.lake/build/lib/lean')]))
    args = [str(home / '.elan/bin/lean'), '-j2', '--trust=0', '-DwarningAsError=true',
            '--root=' + str(path.parent)]
    if export:
        args += ['-o', str(tmp / (path.stem + '.olean'))]
    run(args + [str(path)], cwd=ROOT/'lean', env=env, check=True)


def main():
    record = HERE.parents[1] / 'results' / (HERE.name + '.json')
    if record.is_file():
        pin = json.loads(record.read_text())['review']['pin']
        assert pin['revision'] == REV and len(pin['files']) == 7
        for path, digest in pin['files'].items():
            assert sha256(blob(path)).hexdigest() == digest
        print('All seven pinned digests match.', flush=True)
    run([sys.executable, '-B', str(HERE / 'controls.py')], check=True)
    with TemporaryDirectory() as directory:
        tmp = Path(directory)
        for source, names in ((PARENT, ('toy.py', 'Rows.lean', 'Residues.lean')),
                              (EARLIER, ('Fixing.lean', 'Wires.lean'))):
            for name in names:
                (tmp / name).write_bytes(blob((source / name).relative_to(ROOT)))
        for name in ('Rows', 'Residues', 'Fixing', 'Wires'):
            lean(tmp / (name + '.lean'), tmp, name in ('Rows', 'Fixing'))
        for name in ('Transition', 'Slots', 'Grid', 'Amplify'):
            lean(HERE / (name + '.lean'), tmp)
        run([sys.executable, '-B', str(tmp / 'toy.py')], cwd=tmp, check=True)


if __name__ == '__main__':
    main()
