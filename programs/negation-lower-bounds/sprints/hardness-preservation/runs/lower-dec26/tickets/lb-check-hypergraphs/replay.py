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
PIN = 'b13a690b45258a88d2ca28d03e2f111788923dee'
PARENT = 'lb-residual-triples'
HASHES = {
    'Cores.lean': 'dc8ca3a0e45591bf7f196d25b68da806f8570dec164ca9ad8a1e404258e66083',
    'Join.lean': '94fa7a8e0534a9d8418e517fe112d398375649911efebcc01f417260fa53a18f',
    'Link.lean': 'a2a205063ccbf2aed2152766c27249808c3ac70aa4ca1839225465198323fde7',
    'audit.py': 'f90f8fe3b216d887d34a89e27be4b32b029a5ff12159a14975a5213ce3156f3b',
    'comparison.md': '76b6328c6b1dc3dfa0c634735d6a67f36588fc7da71a5ea34c071e8a6a9e9891',
    'deletions.md': '6a567db78fc38ceafc348aeea141d0b7f62fcf1e29ebf9eaa073bff19c1b75d3',
    'links.md': '2f72c46897abe0c182a5215deb5a15a2a067afa882896f71f1c9a70e13d0caea',
    'replay.py': '93f69b4d5b3837a23944f04084ab6ff8ecc77f3ed2bb0a26199dba86e77c2365',
}
DEPS = {
    'Colors': ('lb-residual-thresholds', '66e5a839b37631e1df797e034d21fffae1f71cb0'),
    'Terminal': ('lb-check-induced', 'ceff3e9797550b5f92041b549f4bcc5592a10ce5'),
}
LEAN = Path.home() / '.elan/bin/lean'
LIBS = [str(p.resolve()) for p in Path('../math/.lake/packages').glob('*/.lake/build/lib/lean')
        if p.is_dir()]


def pinned(rev, ticket, file):
    return subprocess.check_output(['git', 'show', f'{rev}:{TICKETS}/{ticket}/{file}'])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without optimization")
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
        local = ['Layers', 'Exposure', 'Cutoff', 'Collision']
        for unit in local:
            file = f'{unit}.lean'
            (tmp / file).write_bytes((HERE / file).read_bytes())
        subprocess.run([LEAN, '--version'], cwd=ROOT / 'lean', check=True)
        for unit in [*DEPS, 'Cores', 'Link', 'Join', *local]:
            file = tmp / f'{unit}.lean'
            subprocess.run([LEAN, '--trust=0', '-t0', '-DwarningAsError=true',
                            f'--root={path}', '-o', file.with_suffix('.olean'), file],
                           env=env, cwd=ROOT / 'lean', check=True)
        # Keep the source at the pin. Run only its local deletion controls.
        audit = runpy.run_path(str(tmp / 'audit.py'))
        audit['dependencies']()
        audit['miniature']()
    runpy.run_path(str(HERE / 'stress.py'), run_name='__main__')
