"""Signed-rescaling and net correction checks, exact over the rationals."""
from fractions import Fraction as F
from random import Random
from itertools import product

from merge import hinge, dot


def selection():
    checked = 0
    for n in range(1, 17):
        for t in range(1, n+1):
            a = 1 << (t.bit_length()-1)
            p = F(1, 4*a)
            assert t*p*(1-p)**(t-1) >= F(1, 8)
            checked += 1
    return checked


def simulate(rows, raw, out, signs):
    def execute(slots):
        g, x = [], []
        for i, row in enumerate(rows):
            v = raw[i]+dot(row, x)
            g.append(v)
            x.append(hinge(v) if slots[i] is None else slots[i]*v)
        return g, x

    n = len(rows)
    base_g, base_x = execute([None]*n)
    alt = [execute(s) for s in signs]
    shifts, ideal = [[(1-len(alt))*b[i] + sum(z[k][i] for z in alt) for i in range(n)]
                     for k, b in enumerate((base_g, base_x))]
    plain, paid, errors, slopes = [], [], [], []
    hits = collisions = 0
    for i, row in enumerate(rows):
        strict = [j for j, s in enumerate(signs) if s[i] is not None]
        changes = [j for j, z in enumerate(alt) if z[0][i] != base_g[i]]
        count = len(strict)
        pos = sum(signs[j][i] for j in strict)
        hits += (count == 1)
        collisions += (0 < pos < count)
        v = shifts[i]
        assert v == raw[i]+dot(row, paid)
        lhs = ideal[i] - ((1-count)*hinge(v)+pos*v)
        defect = ((1-len(alt))*hinge(base_g[i]) +
                  sum(hinge(z[0][i]) for z in alt) - hinge(v))
        for j in strict:
            w = alt[j][0][i]
            side = signs[j][i]
            defect += (hinge(v)-side*v) - (hinge(w)-side*w)
        assert defect == lhs
        # If this mark occurs, replay just the needed ideal value.
        need = any(j != k for j in changes for k in set(changes) | set(strict))
        if not need:
            assert defect == 0
        paid.append(ideal[i] if need else (1-count)*hinge(v)+pos*v)
        errors.append(defect)
        other = raw[i]+dot(row, plain)
        plain.append((1-count)*hinge(other)+pos*other)
        sec = F(hinge(v)-hinge(other), v-other) if v != other else F(0)
        assert 0 <= sec <= 1
        slopes.append(pos+(1-count)*sec)
    assert paid == ideal
    adj = list(out)
    for i in reversed(range(n)):
        for j, a in enumerate(rows[i]):
            adj[j] += adj[i]*slopes[i]*a
    change = dot(out, ideal)-dot(out, plain)
    assert change == dot(adj, errors)
    return hits, collisions, int(any(errors)), int(any(errors) and change == 0)


def test():
    rng = Random(3016)
    counts = [0]*4
    for _ in range(1500):
        n = 9
        rows = [[rng.randrange(-2, 3) for _ in range(i)] for i in range(n)]
        raw, out = [[rng.randrange(-3, 4) for _ in range(n)] for _ in (0, 1)]
        signs = [[rng.choice([None, None, None, 0, 1]) for _ in range(n)]
                 for _ in range(rng.randrange(2, 9))]
        counts = [a+b for a, b in zip(counts, simulate(rows, raw, out, signs))]
    assert min(counts) > 0
    return counts


def common():
    cases = 0
    for n in range(1, 7):
        for signs in product((None, 0, 1), repeat=n):
            for x in range(-2, 3):
                t = sum(a is not None for a in signs)
                s = signs.count(1)
                value = (1-n)*hinge(x)+sum(hinge(x) if a is None else a*x for a in signs)
                assert value == (1-t)*hinge(x)+s*x
                cases += 1
    return cases


if __name__ == "__main__":
    print("bands, identical-input cases", selection(), common())
    print("exactly once, opposite, nonzero errors, net zero", *test())
