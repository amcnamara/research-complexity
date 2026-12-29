"""Check the shared AND/OR mass formula on finite, synthetic parity cubes.

The lower certificates are signed cube sums with fixed corner weights.
No optimization library, floating-point tolerances or external inputs.
"""
from functools import cache
from itertools import combinations, product


def price(n, r):
    if n == 1 or r >= 3*n-4:
        return 1
    q, rem = divmod(r, 3)
    return 3 * 2**(n-q-3) if rem == 2 else 2**(n-q-1)


def subsets(pool, full):
    masks = {full}
    for y in pool:
        masks |= {m & v for m in masks for v in (y, full ^ y)}
    return masks


def grow(pool, full):
    # Negations are free. Choose the representative zero on the first row.
    for f, g in combinations(pool, 2):
        for h in (f & g, f & ~g, g & ~f, full ^ (f | g)):
            g0 = h if not h & 1 else full ^ h
            if g0 and g0 not in pool:
                yield pool | {g0}


def weights(n):
    # Restrict some coordinates, then keep alternating signs, tilt one pair
    # or test the no-spare-bit case of two disjoint pairs.
    for fixed in product((-1, 0, 1), repeat=n):
        free = [i for i, c in enumerate(fixed) if c == -1]
        if not free:
            continue
        base = [(-1)**v.bit_count()
                if all(c == -1 or c == v >> i & 1 for i, c in enumerate(fixed))
                else 0 for v in range(2**n)]
        yield base
        for i, j in combinations(free, 2):
            for parity in range(2):
                yield [w * (1 + (((v >> i) ^ (v >> j) ^ parity) & 1))
                       for v, w in enumerate(base)]
        if len(free) == 4:
            for j in free[1:]:
                i = free[0]
                u, t = [a for a in free if a not in (i, j)]
                for p, q in product((0, 1), repeat=2):
                    yield [w * (1 + (((v >> i) ^ (v >> j) ^ p) & 1))
                           * (1 + (((v >> u) ^ (v >> t) ^ q) & 1))
                           for v, w in enumerate(base)]


def certificate(n, wanted):
    # Any signed vector proves a lower bound: every legal atom must
    # correlate by at most the target correlation divided by the price.
    full = (1 << (1 << n))-1
    for w in weights(n):
        budget = min(sum(w[v] for v in range(2**n) if v.bit_count() % 2 == 0),
                     -sum(w[v] for v in range(2**n) if v.bit_count() % 2))
        if budget < wanted * max(map(abs, w)):
            continue

        @cache
        def score(mask, w=tuple(w)):
            return sum(a for v, a in enumerate(w) if mask >> v & 1)

        bound = budget // wanted
        if abs(score(full)) <= bound:
            yield lambda mask, s=score, b=bound: abs(s(mask)) <= b


def verify_pools(n, limit):
    inputs = frozenset(sum(((v >> i) & 1) << v for v in range(2**n))
                       for i in range(n))
    full = (1 << (1 << n))-1
    level = {inputs}
    counts = []
    for r in range(limit+1):
        tests = list(certificate(n, price(n, r)))
        nxt = set()
        for pool in level:
            masks = subsets(pool, full)
            assert any(all(test(m) for m in masks) for test in tests), (n, r, pool)
            if r < limit:
                nxt.update(grow(pool, full))
        counts.append(len(level))
        level = nxt
    print(n, "inputs, distinct pools by nonredundant gate count", counts)


def upper(n, r):
    # Produce the claimed odd indicator as a disjoint sum of terms.
    full = (1 << (1 << n))-1
    wires = [sum(((v >> i) & 1) << v for v in range(2**n)) for i in range(n)]
    gates = 0

    def join(a, b):
        nonlocal gates
        gates += 1
        return a & b

    def combine_pair():
        a, b = wires.pop(), wires.pop()
        clauses = (full ^ join(a, b), full ^ join(full ^ a, full ^ b))
        return a, b, clauses

    for _ in range(min(r//3, n-1)):
        _, _, clauses = combine_pair()
        wires.append(join(*clauses))
    if r-gates >= 2 and len(wires) >= 2:
        a, b, odd = combine_pair()
        head = [(1, odd), (0, (a, b)), (0, (full ^ a, full ^ b))]
    else:
        head = [(0, ())]
    assert gates <= r
    terms = []
    for assignment in product((0, 1), repeat=len(wires)):
        for parity, factors in head:
            if (sum(assignment) + parity) % 2:
                term = full
                for y in factors:
                    term &= y
                for y, sign in zip(wires, assignment):
                    term &= y if sign else full ^ y
                terms.append(term)
    assert len(terms) == price(n, r)
    union = 0
    for t in terms:
        assert t and not (union & t)
        union |= t
    assert union == sum((v.bit_count() % 2) << v for v in range(2**n))


if __name__ == "__main__":
    for n in range(1, 11):
        for r in range(3*n+1):
            upper(n, r)
    print("checked disjoint upper representations through 10 inputs")
    for n, limit in [(2, 2), (3, 4), (4, 4)]:
        verify_pools(n, limit)
