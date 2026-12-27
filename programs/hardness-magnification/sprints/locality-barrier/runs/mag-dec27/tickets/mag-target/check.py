"""Finite checks of the Hamming factors. The eight-bit toy labels are not MCSP."""

from collections import Counter
from functools import cache
from itertools import product

# Three address bits, at most two levels and three splits. Each of the eight
# truth-table bits is represented by a distinct bit of an integer.
N = 8
CUBE = (1 << N) - 1
ROOT = (CUBE, frozenset(range(3)), 3)
EDITS = (0,) + tuple(1 << i for i in range(N))
DENOMINATORS = (1, 2, 1 << 80)  # shifts 1 / denominator
actions = {}


@cache
def traces(state):
    """List all annotated trees. Equal outputs can have distinct traces."""
    mask, free, budget = state
    out = []
    for label in (0, 1):
        action = (state, "stop", label)
        word = label * mask
        actions[action] = (word, ())
        out.append((word, (action,)))
    if len(free) > 1:
        for bit in sorted(free):
            a = sum(1 << i for i in range(N) if (mask >> i) & 1 and not (i >> bit) & 1)
            for k in range(budget):
                left = (a, free - {bit}, k)
                right = (mask ^ a, free - {bit}, budget - 1 - k)
                action = (state, "split", bit, k)
                actions[action] = (None, (left, right))
                for (x, u), (y, v) in product(traces(left), traces(right)):
                    out.append((x | y, (action,) + u + v))
    return tuple(out)


def column_factors(y):
    # Evaluate the minimum directly over the listed tables at each reached
    # state, independently of the child-price difference used by the factor.
    @cache
    def price(state):
        return min(((c ^ y) & state[0]).bit_count() for c, _ in traces(state))

    v = {}
    for a, (word, children) in actions.items():
        cost = (sum(map(price, children)) if children else
                ((word ^ y) & a[0][0]).bit_count())
        v[a] = cost - price(a[0])
    assert min(v.values()) >= 0 and price(ROOT) >= 2
    return v, price(ROOT)


def check_edited(masks):
    trees = traces(ROOT)
    descriptions = [(c ^ g ^ e, c ^ g, e, g, Counter(path))
                    for g in masks for c, path in trees for e in EDITS]
    rows = {x for x, *_ in descriptions}
    columns = set(range(1 << N)) - rows
    assert (len(rows), len(columns)) == ((174, 82) if len(masks) == 1 else (216, 40))
    boundary, matters, overlap = False, set(), False
    checked = 0
    for y in columns:
        charts = {g: column_factors(y ^ g) for g in masks}
        for x, c, e, g, u in descriptions:
            v, p = charts[g]
            tree = sum(m * v[a] for a, m in u.items())
            assert tree == (c ^ y).bit_count() - p
            repair = 0
            for i in range(N):
                if (e >> i) & 1:
                    b = (c >> i) & 1
                    dy = (y >> i) & 1
                    repair += 2 * (b == dy)
                    matters.add((b, dy))
            distance = (x ^ y).bit_count()
            boundary |= distance == 1
            overlap |= repair > 0 and tree > 0
            for q in DENOMINATORS:
                # Multiply every entry by q. No rounding even for 2^-80.
                col = q * (p - 1) - 1
                row = 1 - e.bit_count()
                assert col >= 0 and row >= 0
                assert q * (tree + row + repair) + col == q * distance - 1
                checked += 1
    assert boundary and overlap and len(matters) == 4
    print(f"masks={len(masks)}, toy traces={len(trees)}, actions={len(actions)}, rows={len(rows)}, "
          f"columns={len(columns)}, entries per shift={len(rows)*len(columns)}, "
          f"shifted description pairs={checked}")


def check_sparse():
    checked = 0
    for radius in (1, 2, 3):
        for x in range(1 << N):
            if x.bit_count() > radius:
                continue
            for y in range(1 << N):
                weight = y.bit_count()
                if weight <= radius:
                    continue
                for q in DENOMINATORS:
                    # Products are scaled by q * radius.
                    terms = [2 * q * radius * (1 - ((y >> i) & 1))
                             + q * (weight - radius) - 1
                             for i in range(N) if (x >> i) & 1]
                    terms.append((radius - x.bit_count()) * (q * weight - 1))
                    assert min(terms) >= 0
                    assert sum(terms) == radius * (q * (x ^ y).bit_count() - 1)
                    checked += 1
    print(f"sparse shifted pairs={checked}")


def check_counts():
    # Integer arithmetic only. Do not allocate tables of length 2^n.
    for n in (65536, 65537, 99991, 131071, 131072):
        b = n.bit_length() - 1
        q, s, t = (n+b-1)//b, n*n//8, n*b//8
        gates = n + 2 + 3*s + q*(2 << b) + t*q + 4
        assert gates <= n*n
        # Sum binom(n,j) 2^j for j <= n/5 is at most
        # (1+2/8)^n * 8^(n/5). Clear denominators and fifth roots.
        scale = (s+1)*(2+n*s)
        assert scale**5 * 5**(5*n) * 8**n < 2**(15*n)
        print(f"n={n}, gates={gates}, budget={n*n}")


if __name__ == "__main__":
    parity = sum((i.bit_count() % 2) << i for i in range(N))
    check_edited((0,))
    check_edited((0, parity))
    check_sparse()
    check_counts()
