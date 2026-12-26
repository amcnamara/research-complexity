"""Build from the review pins in a fresh temporary directory. Run at the repo root."""
import os
from pathlib import Path
from subprocess import check_output, run
from tempfile import TemporaryDirectory

ROOT = Path.cwd()
HERE = Path(__file__).resolve().parent
TICKETS = HERE.parent.relative_to(ROOT)
PARENT = '610bd7ccd2c566eb3455918088daa3dc060e58b7'
PINS = {
    'Colors': ('lb-residual-thresholds', '66e5a839b37631e1df797e034d21fffae1f71cb0'),
    'Ranks': ('lb-residual-weighted', '82255e09f501b98cb4c4dfdb3afc3d96d7fcb624'),
    'Peel': ('lb-residual-induced', PARENT),
    'Common': ('lb-residual-induced', PARENT),
    'Mass': ('lb-residual-induced', PARENT),
}
LEAN = Path.home() / '.elan/bin/lean'
LIBS = [str(p.resolve()) for p in Path('../math/.lake/packages').glob('*/.lake/build/lib/lean')
        if p.is_dir()]

with TemporaryDirectory() as d:
    env = dict(os.environ, LEAN_PATH=os.pathsep.join([d, *LIBS]))
    for unit in [*PINS, 'Volume', 'Terminal', 'Guard']:
        file = Path(d) / f'{unit}.lean'
        if unit in PINS:
            ticket, rev = PINS[unit]
            data = check_output(['git', 'show', f'{rev}:{TICKETS}/{ticket}/{unit}.lean'])
        else:
            data = (HERE / file.name).read_bytes()
        file.write_bytes(data)
        run([LEAN, '--trust=0', '-t0', '-DwarningAsError=true', f'--root={d}',
             '-o', file.with_suffix('.olean'), file], env=env, cwd=ROOT / 'lean', check=True)
run(['python3', '-B', HERE / 'stress.py'], check=True)
