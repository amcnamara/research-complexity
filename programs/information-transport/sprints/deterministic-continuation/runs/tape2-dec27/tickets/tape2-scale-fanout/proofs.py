"""Check reader deletion, proof transfer and interactions in isolation."""
from os import environ
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

here = Path(__file__).resolve().parent
root = next(p for p in here.parents if (p/'lean/lean-toolchain').exists())
deps = [('tape2-source', 'Loss', 'c84c83f65b2f928ee26f1b5ff192483c34b193fa'),
        ('tape2-scale-guarded', 'Marked', '5b4e906bb830ada9bc929f925a77de702f2cfeea')]


def main():
    lean = [Path.home()/'.elan/bin/lean', '--trust=0', '-j2', '-DwarningAsError=true']
    with TemporaryDirectory() as name:
        out = Path(name)

        def check(*args):
            run([*lean, *args], cwd=root/'lean', check=True,
                env=dict(environ, LEAN_PATH=name))

        check('--version')
        for folder, module, rev in deps:
            original = (here.parent/folder/f'{module}.lean').relative_to(root)
            data = run(['git', 'show', f'{rev}:{original}'], cwd=root,
                       check=True, capture_output=True).stdout
            source = out/f'{module}.lean'
            source.write_bytes(data)
            check(f'--root={out}', '-o', out/f'{module}.olean', source)
        check(f'--root={here}', here/'Recover.lean')
        check(f'--root={here}', '-o', out/'Cover.olean', here/'Cover.lean')
        check(f'--root={here}', here/'Blocks.lean')
        check(f'--root={here}', here/'Interactions.lean')


if __name__ == '__main__':
    main()
