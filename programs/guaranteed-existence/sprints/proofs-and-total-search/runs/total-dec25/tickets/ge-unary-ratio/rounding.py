"""Rectangular coefficient rounding on two explicit proof lists, using standard Python."""
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path
from runpy import run_path

EMPTY = frozenset()


def clean(terms):
    out = Counter()
    for u, c in terms:
        out[u] += c
    return {u: w for u, w in out.items() if w}


def expand(terms):
    """Return ordinary multilinear coefficients, by variable set."""
    total = Counter()
    for u, coefficient in terms:
        assert len(u) == len(dict(u))
        head = frozenset(x for x, v in u if v)
        part = {head: coefficient}
        for x, v in u:
            if not v:
                part.update({m | {x}: -c for m, c in part.items()})
        total.update(part)
    return {m: c for m, c in total.items() if c}


def group(terms, d):
    by_set = defaultdict(list)
    out = []
    for u, w in terms.items():
        assert len(u) <= d
        if len(u) == d:
            by_set[frozenset(x for x, _ in u)].append((u, w))
        else:
            out.append((w, [(u, 1)]))

    def sign(u):
        return (-1)**sum(v == 0 for _, v in u)

    for group_list in by_set.values():
        assert not sum(sign(u)*w for u, w in group_list)
        pivot = group_list[0][0]
        for u, w in group_list[1:]:
            out.append((w, [(u, 1), (pivot, -sign(pivot)*sign(u))]))
    return out


def add(target, poly, scale):
    if scale:
        for monomial, coefficient in poly.items():
            target[monomial] += scale*coefficient


def apply_group(out, columns, multipliers, d):
    for (_, group_terms), poly in zip(columns, multipliers):
        for m, c in poly.items():
            if not c:
                continue
            assert len(m) < d
            for u, sign in group_terms:
                v = u | frozenset((x, 1) for x in m)
                if len(v) == len(dict(v)):
                    out[v] += c*sign


def convert(binary, rational, d):
    """Cubes are frozensets of (variable,0/1). Use int and Fraction weights."""
    assert d >= 1 and all(isinstance(w, int) for w in binary.values())
    assert all(isinstance(r, (int, Fraction)) for r in rational.values())
    assert expand(binary.items()) == expand(rational.items()) == {EMPTY: 1}
    g, h = group(binary, d), group(rational, d)
    gp = [expand(terms) for _, terms in g]
    hp = [expand(terms) for _, terms in h]
    left = [Counter({EMPTY: w}) for w, _ in g]
    right = [Counter() for _ in h]
    for i, (w, _) in enumerate(g):
        for j, (r, _) in enumerate(h):
            n = round(w*r)
            add(left[i], hp[j], -n)
            add(right[j], gp[i], n)
    total = Counter()
    apply_group(total, g, left, d)
    apply_group(total, h, right, d)
    output = {u: c for u, c in total.items() if c}
    assert expand(output.items()) == {EMPTY: 1}
    assert all(isinstance(c, int) and len(u) <= 2*d-1 for u, c in output.items())
    bound = 2*sum(map(abs, rational.values())) + 2**(d+2)*len(binary)*len(rational)
    assert sum(map(abs, output.values())) <= bound
    return output


def controls():
    previous = Path(__file__).resolve().parents[1]/"ge-unary-slack"/"check.py"
    build = run_path(str(previous))["build"]

    def proof(t, seed, namespace):
        old = build(t)[4](seed)
        return clean((frozenset(((namespace, x), int(s > 0)) for x, s in u), w)
                     for u, w in old)

    for t in (1, 2, 3):
        binary = proof(t, 2**300+1, "a")
        rational = proof(t, Fraction(1, 3), "a")
        for separation in (False, True):
            if separation:
                p = Fraction(1, 2**511+1)
                rational = clean((u, c*scale) for label, scale in (("b", p), ("c", 1-p))
                                 for u, c in proof(t, Fraction(1, 3), label).items())
                assert set(binary).isdisjoint(rational)
            result = convert(binary, rational, 3)
            print(t, "disjoint" if separation else "same", "bits",
                  max(abs(c).bit_length() for c in binary.values()),
                  max(c.denominator.bit_length() for c in rational.values()),
                  "degree", max(map(len, result)), "mass", sum(map(abs, result.values())))
    # Lower-width columns and an exact half in the rectangle.
    singleton = {frozenset({("x", i)}): 1 for i in range(2)}
    half = {frozenset({(v, i)}): Fraction(1, 2) for v in ("y", "z") for i in range(2)}
    for d in (1, 2):
        convert(singleton, half, d)
    print("All rectangular conversions passed.")


if __name__ == "__main__":
    controls()
