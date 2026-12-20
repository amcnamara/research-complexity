"""Posterior-component entropy of the six-state pair and cut controls."""
from fractions import Fraction as F
from itertools import permutations
from pathlib import Path
from runpy import run_path


def pairs():
    src = run_path(str(Path(__file__).with_name("i20-coins-seed-region.py")))
    w, p, delta, theta = [src[k] for k in ("w", "p", "delta", "theta")]
    H, entropy, ln = [src[k] for k in ("H", "entropy", "ln")]
    grouped = src["pair"]()*F(1, 2)
    single = H(w)*F(1, 4)+F(3, 4)*sum(
        (1+t*theta)/2*H(w-F(4, 3)*delta*t) for t in (-1, 1))
    wire = F(3, 8)*(ln(F(2))-entropy([F(2, 5), F(3, 5)]))
    for label, a in [("wire", wire), ("paired", wire+H(p)-grouped),
                     ("single", wire+H(p)-single), ("lost", grouped-single)]:
        bound = a.bits()
        assert bound.hi-bound.lo < F(1, 10**18)
        print(label, float(bound.lo), float(bound.hi))
    g = (grouped-single).bits()
    assert g.lo > F(48249, 10**7)
    paired = (wire+H(p)-grouped).bits()
    split = (wire+H(p)-single).bits()
    assert F(248060, 10**7) < paired.lo < paired.hi < F(248061, 10**7)
    assert F(296309, 10**7) < split.lo < split.hi < F(296311, 10**7)
    for order in permutations(range(6)):
        weights = {0: F(0), 1: F(0), 2: F(0)}
        for i in order:
            other = i ^ 1
            if order.index(other) < order.index(i):
                weights[1] += F(1, 6)
            else:
                weights[0] += F(1, 12)
                weights[2] += F(1, 12)
        assert weights == {0: F(1, 4), 1: F(1, 2), 2: F(1, 4)}
        assert sum(i*v for i, v in weights.items())/(1-weights[0]) == F(4, 3)


if __name__ == "__main__":
    pairs()
    print("Six-site orders:", 720)
