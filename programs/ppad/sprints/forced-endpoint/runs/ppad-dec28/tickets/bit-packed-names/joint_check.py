"""Check the cutoff for a joint test, and compile the folding proof."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
from itertools import product


def pairs():
    # Four symbols per role. A predictor gets one guess per role,
    # hence guesses one triple of symbols for each filter value.
    triples = list(product(range(4), repeat=3))
    for x in triples:
        for y in triples:
            if x == y:
                continue
            for guess in triples:
                correct = sum(x[i] == guess[i] for i in range(3))
                correct += sum(y[i] == guess[i] for i in range(3))
                assert correct <= 5
    # The bound of 32 exact triples and 160 individual correct answers
    # is sharp. Arbitrary lists of 32 guesses miss at least 32 triples.
    guessed = [(x, y, z - (z % 2)) for x, y, z in triples]
    assert len(set(guessed)) == 32
    assert sum(x == y for x, y in zip(triples, guessed)) == 32
    assert sum(sum(a == b for a, b in zip(x, y))
               for x, y in zip(triples, guessed)) == 160
    print("paired requests: 64 triples, 32 exact, 160 of 192 requested pairs")


def polarity():
    # Independently chosen fixed reads in a witness can make one
    # composed bit test any prescribed pair by XNOR, XNOR, AND.
    points = list(product(range(2), repeat=2))
    for u, v in points:
        accepted = [(x, y) for x, y in points if (x == u) and (y == v)]
        assert accepted == [(u, v)]
    print("four possible singleton acceptances with two control reads")


def compile_fold():
    here = Path(__file__).resolve().parent
    prior = here.parent / "bit-leading-length"
    project = next(p / "lean" for p in here.parents if (p / "lean/lean-toolchain").is_file())
    lean = shutil.which("lean") or Path.home() / ".elan/bin/lean"
    prefix = subprocess.check_output([lean, "--print-prefix"], cwd=project, text=True)
    binary = Path(prefix.strip()) / "bin/lean"
    subprocess.run([binary, "--version"], check=True)
    with tempfile.TemporaryDirectory() as obj:
        for folder, name in [(prior, "Erase"), (here, "Fold")]:
            subprocess.run([binary, "-o", Path(obj) / (name + ".olean"), name + ".lean"],
                           env=dict(os.environ, LEAN_PATH=obj), cwd=folder, check=True)


if __name__ == "__main__":
    pairs()
    polarity()
    compile_fold()
