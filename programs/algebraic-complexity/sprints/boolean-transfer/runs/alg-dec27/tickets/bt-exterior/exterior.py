"""Small exact checks for exterior.md. Bit zero is the affine constant.
The next n positions are inputs, followed by g temporary AND outputs.
Only the reference evaluation uses the Boolean truth table.
"""
from itertools import combinations, product
from math import comb
from random import Random


def positions(m):
    while m:
        b = m & -m
        yield b
        m ^= b


def toggle(poly, key):
    if key in poly:
        poly.remove(key)
    else:
        poly.add(key)


def parity(a):
    return a.bit_count() & 1


def anf(n, gates, out):
    v = []
    for a in range(1 << n):
        x = 2*a+1
        for i, (left, right) in enumerate(gates):
            x |= (parity(left & x) * parity(right & x)) << (1+n+i)
        v.append(parity(out & x))
    for i in range(n):
        for j in range(1 << n):
            if j >> i & 1:
                v[j] ^= v[j ^ (1 << i)]
    return {2*j for j, y in enumerate(v) if y}


def project(n, forms, sinks):
    """The forms have to be one. Eliminate sinks first, requiring unique fibers."""
    rows = [a ^ 1 for a in forms]
    result = []
    for p in list(positions(sinks)) + [2 << i for i in range(n)]:
        pivot = next((a for a in rows if p & a), None)
        if pivot is None:
            if p & sinks:
                return None
            continue
        rows.remove(pivot)
        rows = [a ^ pivot if p & a else a for a in rows]
        if not (p & sinks):
            result.append(pivot ^ 1)
    assert all(a in (0, 1) for a in rows)
    return None if any(rows) else result


def exterior(forms, losses, sinks):
    """Independent reference per schedule, keeping all surviving monomials."""
    poly = {0}
    for i, form in enumerate(forms):
        new = set()
        for x in poly:
            if i in losses:
                if parity((x | 1) & form):
                    new.add(x)
            else:
                for b in positions(form & ~(x | 1)):
                    toggle(new, x | b)
        poly = new
    return {x ^ sinks for x in poly if x & sinks == sinks}


# Formal monomials use a packed exponent vector. The low byte is the z
# exponent. Integer addition multiplies monomials. No Boolean reduction.
def mul(a, b):
    r = set()
    for x in a:
        for y in b:
            assert all(((x >> i) & 255)+((y >> i) & 255) < 256
                       for i in range(0, max(x.bit_length(), y.bit_length()), 8))
            toggle(r, x+y)
    return r


def det(A):
    # Laplace expansion is just the small-instance checker.
    if not A:
        return {0}
    i = min(range(len(A)), key=lambda k: sum(map(bool, A[k])))
    B = A[:i]+A[i+1:]
    ans = set()
    for j, a in enumerate(A[i]):
        if a:
            ans ^= mul(a, det([row[:j]+row[j+1:] for row in B]))
    return ans


def determinant(n, forms, losses, sinks, enabled):
    """One tied parameter. Every loss in 'enabled' is switched on."""
    cols = [2 << i for i in range(n)] + list(positions(sinks))
    W = []
    scalar = {0}
    for i, form in enumerate(forms):
        if i not in losses:
            W.append([{0} if form & b else set() for b in cols])
        elif i in enabled:
            if form & 1:
                scalar = mul(scalar, {0, 1})
            for row in W:
                for j, b in enumerate(cols):
                    if form & b:
                        row[j] = mul(row[j], {0, 1})
    s = sinks.bit_count()
    M = []
    for u in W:
        line = []
        for v in W:
            a = set()
            for j in range(n):
                a ^= mul(mul(u[j], v[j]), {1 << (8+8*j)})
            line.append(a)
        M.append(line+u[n:])
    for k in range(s):
        M.append([u[n+k] for u in W]+[set() for _ in range(s)])
    raw = mul(mul(scalar, scalar), det(M))
    result = set()
    for e in raw:
        assert e & 1 == 0
        powers = [(e >> (8+8*j)) & 255 for j in range(n)]
        assert max(powers) <= 1
        if (e & 255) == 2*len(losses):
            result.add(sum(a << (1+j) for j, a in enumerate(powers)))
    return result


def test_schedule(n, forms, losses, sinks, counters, formal):
    ref = exterior(forms, losses, sinks)
    if formal:
        found = set()
        for i in range(len(losses)+1):
            for enabled in combinations(losses, i):
                found ^= determinant(n, forms, losses, sinks, enabled)
                counters[2] += 1
        assert found == ref, (n, forms, losses, sinks, found, ref)
    return ref


def derived(n, gates, out, counters, formal):
    g = len(gates)
    direct, compressed = set(), set()
    for use in range(1 << g):
        sinks = use << (n+1)
        keep = (1 << (n+1))-1 | sinks
        # Drop the global constant of the output for positive layers.
        forms = [out & keep & ~1]
        for i in reversed(range(g)):
            if use >> i & 1:
                forms += [a & keep for a in gates[i]]
        u = use.bit_count()
        reduced = project(n, forms, sinks)
        if reduced is not None:
            assert len(reduced) <= u+1
        for d in range(1, min(n, u+1)+1):
            full, small = set(), set()
            for J in combinations(range(1, len(forms)), u+1-d):
                full ^= test_schedule(n, forms, J, sinks, counters, formal)
                counters[0] += 1
            if reduced is not None:
                for J in combinations(range(len(reduced)), max(0, len(reduced)-d)):
                    if len(reduced) >= d:
                        small ^= test_schedule(n, reduced, J, 0, counters, formal)
                        counters[1] += 1
            assert full == small, (n, gates, out, use, d, full, small)
            direct ^= full
            compressed ^= small
    ref = anf(n, gates, out)-{0}
    assert direct == compressed == ref
    return ref


def price(g, h):
    return sum(comb(g, k)*comb(g+1-k, h-k)*2**(h-k) for k in range(h+1))


def run():
    counts = [0, 0, 0]
    rng = Random(784)
    cases = [
        (2, [], 7),
        (2, [(2, 4), (8, 8)], 16),           # repeated AND on both ports
        (3, [(2, 4), (16, 2)], 32),          # zero top wedge, next survives
        (3, [(3, 5), (17, 9)], 33),
        (4, [(2, 2), (4, 4), (32, 64)], 128),
        (3, [(2, 4), (16, 8), (32, 16)], 65),
        (2, [(3, 4), (2, 8)], 16),          # identically zero
    ]
    for n, gates, out in cases:
        derived(n, gates, out, counts, True)
    for a, b, c in product(range(8), range(8), range(16)):
        derived(2, [(a, b)], c, counts, True)
    for n, g, reps in ((3, 2, 140), (3, 3, 40), (5, 4, 40), (6, 5, 36)):
        for j in range(reps):
            gates = [tuple(rng.randrange(1 << (n+i+1)) for _ in range(2))
                     for i in range(g)]
            out = rng.randrange(1 << (n+g+1))
            derived(n, gates, out, counts, g <= 3 and j < 25)
    # Naively tying all losses also admits a square from a single position.
    forms = [16, 2, 8, 3, 4]
    J = (3, 4)
    assert determinant(2, forms, J, 24, J) == {2}
    assert not exterior(forms, J, 24)
    for g in range(50):
        for h in range(g+1):
            assert price(g, h) == (comb(g, h)*3**h +
                                   (2*comb(g, h-1)*3**(h-1) if h else 0))
    print("7 directed, 1024 exhaustive one-gate, 256 seeded circuits")
    print("direct schedules, projected schedules, formal determinants", *counts)
    print("naive tie failed as predicted, 1275 price identities passed")


if __name__ == "__main__":
    run()
