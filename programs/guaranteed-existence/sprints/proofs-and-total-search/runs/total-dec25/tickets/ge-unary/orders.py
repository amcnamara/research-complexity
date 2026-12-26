"""Verify the selected minor and the signed residue conversion in conversion.md."""
from fractions import Fraction as Q
from itertools import chain
from math import lcm

from degree import blocks, clauses, identity, rank


def gadget(p):
    for h in range(p):
        left = [f"u{h}_{i}" for i in range(4)]
        right = [f"v{h}_{i}" for i in range(3)]
        for i, j in [(i, 2) for i in range(4)] + [(3, 0), (3, 1)]:
            yield tuple(v for v in left + right if v not in (left[i], right[j]))


def reference(cube):
    return not any(v.startswith("p") and b for v, b in cube)


def rows(R, C):
    """Return the four groups of assignments, as sets of true variables."""
    cuts = lambda i: {f"y{k}" for k in range(1, i + 1)}
    for i, row in enumerate(R):
        yield cuts(i) | set(row)
    names = sorted(set(chain.from_iterable(R)))
    for j in names:
        for l, _, _ in blocks(R, j):
            yield cuts(l) | (set(R[l]) ^ {j})
    for j in names:
        for l, r, e in blocks(R, j):
            if l == 0 or r == len(R):
                continue
            # Only the cut at r is one among the internal cut variables.
            # Other rising cubes can all be switched off independently.
            ones = {f"y{r}"}
            if 1-e:
                ones.add(j)
            for k in names:
                if k != j and any(b == r and a > 0 and t for a, b, t in blocks(R, k)):
                    ones.add(k)
            yield ones
    for cube in C:
        if not reference(cube):
            yield {name for name, b in cube if b}


def inverse(A):
    """Exact row arithmetic on this explicit square minor."""
    n = len(A)
    aug = [{**{j: Q(1) for j in ones}, n+i: Q(1)} for i, ones in enumerate(A)]
    det = Q(1)
    for j in range(n):
        i = next(i for i in range(j, n) if j in aug[i])
        if i != j:
            aug[i], aug[j] = aug[j], aug[i]
            det = -det
        d = aug[j][j]
        det *= d
        aug[j] = {k: v/d for k, v in aug[j].items()}
        for row in aug:
            if row is aug[j] or j not in row:
                continue
            scale = row[j]
            for k, v in aug[j].items():
                row[k] = row.get(k, 0) - scale*v
                if not row[k]:
                    del row[k]
    return det, [{k-n: v for k, v in row.items() if k >= n} for row in aug]


def check(p):
    R = list(gadget(p))
    C = clauses(R)
    free = [u for u, (j, _, b) in C.items()
            if b is None and j[0] == "v" and j.endswith("_2") and reference(u)]
    basis = [u for u in C if u not in free]
    assert len(free) == p
    assert rank(C) == len(basis)
    events = list(rows(R, C))
    assert len(events) == len(basis)

    def active(u, x):
        return all((v in x) == b for v, b in u)

    A = [{i for i, u in enumerate(basis) if active(u, x)} for x in events]
    det, inv = inverse(A)
    assert abs(det) == 3**p
    L = max(sum(map(abs, row.values())) for row in inv)
    center = [sum(row.values()) for row in inv]
    assert max(map(abs, center)) == Q(1, 3)
    identity(zip(basis, center))
    # Each block has weights 1+2z and -1-3z for any integer z.
    z = 2**(10*p)
    w = {u: s*(1+2*z if j[0] == "u" else -1-3*z) for u, (j, s, _) in C.items()}
    identity(w.items())
    original = sum(map(abs, w.values()))
    for u in free:
        seen = {i for i, x in enumerate(events) if active(u, x)}
        coords = [sum((v for i, v in row.items() if i in seen), Q(0)) for row in inv]
        order = lcm(*(a.denominator for a in coords))
        assert order == 3
        count = round(Q(w[u], order))
        w[u] -= count*order
        for col, a in zip(basis, coords):
            w[col] += count*order*a
    identity(w.items())
    assert all(abs(v) == 1 for v in w.values())
    print(p, len(C), len(basis), abs(det), L, original, sum(map(abs, w.values())))


if __name__ == "__main__":
    print("blocks k rank determinant inverse_row_norm before after")
    for size in (1, 2, 4, 8):
        check(size)
