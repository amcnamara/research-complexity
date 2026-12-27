"""Run the ticket proof and the earlier price dependency with pinned sources."""
from os import environ
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

here = Path(__file__).resolve().parent
root = next(p for p in here.parents if (p/'lean/lean-toolchain').exists())
deps = [('tape2-source', 'Loss', 'c84c83f65b2f928ee26f1b5ff192483c34b193fa'),
        ('tape2-scale-typical', 'EditedGraph', '2595a8fb1d61518078b1fcc7cf44b41b1389c973')]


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
        check(f'--root={here}', '-o', out/'Marked.olean', here/'Marked.lean')
        check(f'--root={here}', here/'Boundary.lean')


if __name__ == '__main__':
    main()
