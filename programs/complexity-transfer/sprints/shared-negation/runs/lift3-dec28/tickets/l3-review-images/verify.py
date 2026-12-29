"""Replay the image review, using the authorized git objects for every dependency."""
from hashlib import sha256
import json
import os
from pathlib import Path
from subprocess import PIPE, check_output, run
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'GOAL.md').is_file())
REV = '6e1abb0bb3a03ff070c6455ee3ab43fa0442d89f'
PARENT = HERE.parent / 'l3-dual-images'


def git(*args):
    return check_output(['git', *args], cwd=ROOT)


def fetch(path):
    return git('show', REV + ':' + str(path.relative_to(ROOT)))


def pin_check():
    result = HERE.parents[1] / 'results' / (HERE.name + '.json')
    files = git('ls-tree', '-r', '--name-only', REV, '--',
                str(PARENT.relative_to(ROOT)),
                str((result.parent / (PARENT.name + '.json')).relative_to(ROOT)))
    digests = {s: sha256(fetch(ROOT / s)).hexdigest() for s in files.decode().splitlines()}
    assert len(digests) == 6 and all(Path(s).parent == PARENT.relative_to(ROOT) for s in digests)
    if result.exists():
        record = json.loads(result.read_text())['review']
        pin = record['pin']
        assert record['freeze']['at'] < pin['at']
        assert pin['revision'] == REV and pin['files'] == digests
        print('All six hashes match the published pin.', flush=True)


def replay(tmp):
    home = Path.home()
    libs = home / 'Workspace/math/.lake/packages'
    env = os.environ.copy()
    env['LEAN_PATH'] = os.pathsep.join(map(str, [tmp, *libs.glob('*/.lake/build/lib/lean')]))
    lean = [str(home / '.elan/bin/lean'), '-j2', '--root=' + str(tmp),
            '--trust=0', '-DwarningAsError=true']
    count = 0
    for src, names in [(PARENT, ['Live', 'Ranks']),
                       (HERE.parent / 'l3-joined-weights', ['Rows']),
                       (HERE.parent / 'l3-review-middle', ['Transition']),
                       (HERE.parent / 'l3-review-independent', ['Wires']),
                       (HERE, ['Combo', 'Cover', 'Padding'])]:
        for stem in names:
            dest = tmp / (stem + '.lean')
            source = src / dest.name
            dest.write_bytes(source.read_bytes() if src == HERE else fetch(source))
            args = [*lean, '-o', str(dest.with_suffix('.olean')), str(dest)]
            out = run(args, env=env, cwd=ROOT/'lean', stdout=PIPE, text=True)
            print(out.stdout, end='', flush=True)
            out.check_returncode()
            for line in out.stdout.splitlines():
                if 'depends on axioms:' in line:
                    used = line.split('[')[1].rstrip(']').split(', ')
                    assert set(used) <= {'propext', 'Classical.choice', 'Quot.sound'}
                    count += 1
    assert count == 42, count
    print(count, 'axiom reports', flush=True)
    for name in ('dynamic.py', 'slots.py'):
        dest = tmp / name
        dest.write_bytes(fetch(PARENT / name))
        run([sys.executable, '-B', str(dest)], cwd=tmp, check=True)
    run([sys.executable, '-B', str(HERE / 'flags.py')], cwd=tmp, check=True)


if __name__ == '__main__':
    pin_check()
    with TemporaryDirectory() as folder:
        replay(Path(folder))
