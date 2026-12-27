"""Reproduce the comparison at its original pin, from the repository root."""
import hashlib
import os
from pathlib import Path
import runpy
import subprocess
from tempfile import TemporaryDirectory

ROOT = Path.cwd()
HERE = Path(__file__).resolve().parent
TICKETS = HERE.parent.relative_to(ROOT)
PIN = 'cbd4ec67a8a76535e53845d64e0587b5f46802d1'
PARENT = 'lb-residual-quadratic'
HASHES = {
    'Cap.lean': '70dead9246a51b835ea547e280b69a97a35fa97316741bbf6d43ccfa733ff8c4',
    'Common.lean': 'bd1e047437e5dbf20b16a2c37e5a6af21eac29e9fb13a4f87af9a5dd10386a4e',
    'Levels.lean': '5b4ab622c446ddf98f36052b30d1b343bc6eac52b6a3205ebd22e9ac78213e44',
    'comparison.md': 'f2cb6a6d02ca0b0dadf52d65ac44e0593dc7c2cdbf64b9fe1a3576fffd607f37',
    'deletion.md': '0e0426430e805965a1af4f3e06cf0255ee4693405c66cb630b3e7d939d5d79b1',
    'replay.py': '6f0773e9142d6d3bf0d8c21e2a6e49c213bdf083d95937e1bcb2db7dee996f23',
    'split.md': 'be5021ee969cf40bf49000460ec5c89330d5b5f721fde012877547ee39f0127f',
}
DEPS = {
    'Colors': ('lb-residual-thresholds', '66e5a839b37631e1df797e034d21fffae1f71cb0'),
    'Terminal': ('lb-check-induced', 'ceff3e9797550b5f92041b549f4bcc5592a10ce5'),
    'Collision': ('lb-check-hypergraphs', '7215176e9892a7a7da029d127b2b3e2783b85d79'),
}
LEAN = Path.home() / '.elan/bin/lean'
LIBS = [str(p.resolve()) for p in Path('../math/.lake/packages').glob('*/.lake/build/lib/lean')
        if p.is_dir()]


def pinned(rev, ticket, file):
    return subprocess.check_output(['git', 'show', f'{rev}:{TICKETS}/{ticket}/{file}'])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without optimization")
    revision = subprocess.check_output(
        ['git', '-C', '../math/.lake/packages/mathlib', 'rev-parse', 'HEAD'], text=True).strip()
    if revision != 'c44e0c8ee63ca166450922a373c7409c5d26b00b':
        raise ValueError('Unexpected mathlib revision')
    with TemporaryDirectory() as path:
        tmp = Path(path)
        env = dict(os.environ, LEAN_PATH=os.pathsep.join([path, *LIBS]))
        for file, digest in HASHES.items():
            data = pinned(PIN, PARENT, file)
            if hashlib.sha256(data).hexdigest() != digest:
                raise ValueError(file)
            (tmp / file).write_bytes(data)
        for unit, (ticket, rev) in DEPS.items():
            file = f'{unit}.lean'
            (tmp / file).write_bytes(pinned(rev, ticket, file))
        local = ['Maximum', 'Allocation', 'Quota']
        for unit in local:
            file = f'{unit}.lean'
            (tmp / file).write_bytes((HERE / file).read_bytes())
        subprocess.run([LEAN, '--version'], cwd=ROOT / 'lean', check=True)
        for unit in [*DEPS, 'Cap', 'Levels', 'Common', *local]:
            file = tmp / f'{unit}.lean'
            subprocess.run([LEAN, '--trust=0', '-t0', '-DwarningAsError=true',
                            f'--root={path}', '-o', file.with_suffix('.olean'), file],
                           env=env, cwd=ROOT / 'lean', check=True)
    runpy.run_path(str(HERE / 'stress.py'), run_name='__main__')
