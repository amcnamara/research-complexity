"""Four positions, four symbols, two chosen pairs, 2**18 raw inputs.

This is a small check of the exact producer semantics and controls.
Use a disjunction over the 16 codewords for the pure test in this fixture.
The asymptotic producer instead uses the linear interpolation circuit.
"""
from collections import Counter
from itertools import combinations, product

n, q, t = 4, 4, 2
u0, u1 = 1 << 16, 1 << 17
selector = u0 | u1
size = 1 << 18


def label(i, a):
    return 1 << (q*i + a)


def word(w):
    return sum(label(i, a) for i, a in enumerate(w))


def dot(a, b):
    return (a & b).bit_count() % 2


# GF(4) in the basis (1, z), with z*z = z+1.
mul = ((0, 0, 0, 0), (0, 1, 2, 3), (0, 2, 3, 1), (0, 3, 1, 2))
code = [tuple(a ^ mul[b][i] for i in range(n)) for a, b in product(range(q), repeat=2)]
for i, j in combinations(range(n), 2):
    assert len({(w[i], w[j]) for w in code}) == q**2
pred = {word(w) for w in code}
pure = {word(w) for w in product(range(q), repeat=n)}
groups = [sum(label(i, a) for a in range(q)) for i in range(n)]
pair = [(i, label(i, a) | label(i, b), dot(a, b))
        for i in range(n) for a, b in combinations(range(q), 2)]
col = {m for _, m, _ in pair}
odd = {x | y for i, x, a in pair for j, y, b in pair if i < j and a != b}
q0 = {x | y for x in pure for y in col | pred}
Q = {data | sel for data in q0 for sel in (u0, u1)}
A = {p | f for p in Q for f in odd | {selector}}
K = {p for p in Q if p & u1}


def enabled(supports):
    """Upward closure, adding one raw label at a time."""
    z = bytearray(size)
    for x in supports:
        z[x] = 1
    for i in range(18):
        bit = 1 << i
        for x in range(size):
            if not x & bit and z[x]:
                z[x | bit] = 1
    return z


def by_definition(x):
    data = x & (u0-1)
    occupied = all(data & g for g in groups)
    collision = any((data & g).bit_count() >= 2 for g in groups)
    b = bool(x & selector) and occupied and (collision or data in pred)
    available = [set() for _ in range(n)]
    for i, m, bit in pair:
        if x & m == m:
            available[i].add(bit)
    test = any(bit ^ 1 in available[j] for i, j in combinations(range(n), 2)
               for bit in available[i])
    a = b and (test or (x & selector) == selector)
    f = a or (b and not x & u0)
    assert f == (b and (test or bool(x & u1)))
    return b, a, f


def minima(table):
    return {x for x, hit in enumerate(table) if hit and
            all(not table[x ^ (1 << i)] for i in range(18) if x & (1 << i))}


def verify_raw():
    eb, ea, ek = map(enabled, (Q, A, K))
    f = bytearray(size)
    for x in range(size):
        b, a, decision = by_definition(x)
        assert (b, a, decision) == (eb[x], ea[x], ea[x] | ek[x])
        assert ek[x] == bool(b and x & u1)
        f[x] = decision
    assert any(f[x] and not ea[x] for x in range(size))
    assert any(eb[x] and not f[x] for x in range(size))
    # f itself agrees with B at every guard-zero input (u0 absent).
    # If selection is not required of the producer, B0 OR f has
    # disjoint supports by presence of a selector.
    assert all(f[x] == eb[x] for x in range(size) if not x & u0)
    f_branch = K | A
    assert not (q0 & f_branch)
    assert {w for w in q0 | f_branch if w & selector} == f_branch
    relaxed = enabled(q0 | f_branch)
    assert all(relaxed[x] == eb[x] for x in range(size) if x & selector)
    assert all(relaxed[w] and not eb[w] for w in pred)
    # Changing just one coordinate always destroys the codeword.
    changes = 0
    for w in code:
        for i, a in enumerate(w):
            for b in range(q):
                if a != b:
                    altered = word(w) ^ label(i, a) ^ label(i, b)
                    assert eb[word(w) | u0] and not eb[altered | u0]
                    changes += 1
    print("single changes, disagreements with no selector", changes, sum(relaxed)-sum(eb))
    base, needed = minima(eb), minima(f)
    assert enabled(needed) == f
    extra = {x for x in needed if x & u0}
    assert extra and not extra & base
    for x in extra:
        assert not x & u1
        assert sorted((x & g).bit_count() for g in groups) == [1, 1, 2, 2]
    # Q OR A with tags accepts K and every proof in A. The uncollapsed
    # continuation Q AND (F OR both OR one) has exactly Q union A supports.
    assert enabled(K | A) == f
    assert enabled({w for w in Q | A if f[w]}) == f
    conflicts = (Q - K) & A
    assert conflicts & needed == extra & Q and conflicts & needed
    # For Q AND Q construct concrete pairs for every minimal positive.
    # Every other accepted support is sound by upward closure of the table.
    witnesses = set()
    for x in needed:
        if x & u1:
            assert x in Q
            v = w = x
        else:
            lo = hi = 0
            for g in groups:
                choices = x & g
                lo |= choices & -choices
                hi |= 1 << (choices.bit_length()-1)
            both = next(m for m in col if m & x == m)
            v, w = lo | both | u0, hi | both | u0
        assert v in Q and w in Q and v | w == x
        witnesses.add(v | w)
    assert enabled(witnesses) == f
    print("raw,B,A,K,f", size, sum(eb), sum(ea), sum(ek), sum(f))
    print("distinct Q,A supports, minimal B,f, mandatory new, tagged conflicts, mandatory conflicts",
          len(Q), len(A), len(base), len(needed), len(extra), len(conflicts), len(conflicts & needed))
    return f, needed, conflicts


def verify_cut(f, needed, conflicts):
    # The data formula for D can use the first two positions as its left
    # child. Open it. The rest of D and the codeword term for P are y.
    # This is a genuine one-hole matrix restriction, with all 16 rows
    # and all 16 such contexts present on the selector-zero branch.
    rows = [(a, b) for a, b in product(range(q), repeat=2)]
    ordered = Counter()
    for x, y in product(rows, code):
        support = word(x) | word(y) | u0
        assert support in Q and support not in K
        want = all(x[i] != y[i] for i in range(t)) and sum(
            dot(x[i], y[i]) for i in range(t)) % 2
        assert want == f[support] == (support in needed)
        if want:
            assert support in conflicts
            ordered[support] += 1
    assert max(ordered.values()) <= 2**t
    # Test arbitrary scopes covering the positions, even if a pair would
    # be forbidden by production. Every clean splice that passes the code
    # test forces inside agreement if the outside has at least k symbols.
    cases = clean = accepted = excluded = 0
    for scope in product((1, 2, 3), repeat=n):
        inside = [i for i, bit in enumerate(scope) if bit & 1]
        outside = [i for i, bit in enumerate(scope) if bit & 2]
        if len(outside) < 2:
            continue
        for x, y in product(code, repeat=2):
            cases += 1
            if any(x[i] != y[i] for i in inside if i in outside):
                continue
            clean += 1
            splice = tuple(x[i] if i in inside else y[i] for i in range(n))
            if splice in code:
                assert all(x[i] == y[i] for i in inside)
                accepted += 1
            else:
                excluded += 1
    assert accepted and excluded
    print("actual entries, forced ones, distinct odd supports, max multiplicity",
          len(rows)*len(code), sum(ordered.values()), len(ordered), max(ordered.values()))
    print("scope tests, clean, code, impossible", cases, clean, accepted, excluded)


if __name__ == "__main__":
    verify_cut(*verify_raw())
