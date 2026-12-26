"""Directly evaluate the NOT wires, branches and faulted circuits of fibre.md."""
from itertools import combinations, product
from math import comb
from random import Random

from fibre import make, parameters


def splice(c, q, high, easy, j, old_bit, old_out, fault=None):
    """old_bit(i, previous NOT outputs), old_out(all NOT outputs)."""
    p = c + q
    limit = (1 << p) - (1 << q)
    assert 0 <= j <= limit
    flags = {0: True}
    transcript = 0
    complements = []
    last = False
    for i in range(p):
        half = 1 << (p-1-i)
        bit = any(on and (high or j >= s+half) for s, on in flags.items())
        if i >= c:
            signal = old_bit(i-c, complements)
            bit = bit or (high and signal)
        transcript = 2*transcript + int(bit)
        inv = (fault[1] if fault and fault[0] == i else not bit)
        if i >= c:
            complements.append(inv)
        children = {}
        for s, on in flags.items():
            children[s] = on and inv
            children[s+half] = on and bit
        if i == c-1:
            last = children.pop(limit)
        flags = children
    old = old_out(complements)
    low = any(on and (j > s or (j == s and easy)) for s, on in flags.items())
    return transcript, low or (last and (high or easy) and old)


def control():
    rows = faults = 0
    for c, q in product(range(1, 4), range(5)):
        p = c+q
        k = 1 << q
        limit = (1 << p)-k
        # At fixed input the old decisions on the correct path can be arbitrary.
        # Check both possible values of the final positive cofactor at all ones.
        for high, easy, j, f, r, top in product(
                range(2), range(2), range(limit+1), range(2), range(k), range(2)):
            if (not high and f != easy) or top < f or (r == 0 and top != f):
                continue
            old_bit = lambda i, prev: (r >> (q-1-i)) & 1
            old_out = lambda prev: top if all(prev) else f
            args = c, q, high, easy, j, old_bit, old_out
            assert splice(*args) == (limit+r if high else j, f)
            rows += 1
            if high:
                continue
            for i in range(p):
                if (j, f) == (0, 1) or (j, f) == (limit if i < c else k-1, 0):
                    assert splice(*args, fault=(i, 1-f))[1] != f
                    faults += 1
    print("Abstract branch cases and faulty wires", rows, faults)


def concrete():
    # Small orders outside the asymptotic theorem. Positive clique terms drive
    # a circuit in which each NOT can affect later NOT inputs.
    rng = Random(1907)
    rows = 0
    for v, h, c, q in ((16, 2, 1, 2), (16, 2, 2, 0), (18, 2, 1, 1)):
        k, _, z0, lo, _ = parameters(v, h, 0)
        limit = (1 << (q+c))-(1 << q)
        pairs = list(combinations(range(v), 2))
        data = [make(v, h, 0, lo, j, f, 0) for j, f in
                product(range(limit+1), range(2))]
        data += [set(rng.sample(pairs, a)) for a in range(0, len(pairs)+1, 3)]
        data.append(set(pairs))
        terms = list(combinations(range(v), k))
        rng.shuffle(terms)
        # All rows in parallel, one bit per graph.
        wires = {e: sum(1 << i for i, g in enumerate(data) if e in g) for e in pairs}
        union = 0
        first = []
        for term in terms:
            val = (1 << len(data))-1
            for e in combinations(term, 2):
                val &= wires[e]
            if len(first) < q:
                first.append(val)
            else:
                union |= val
        for i, g in enumerate(data):
            deg = [sum(x in e for e in g) for x in range(v)]
            above = lambda d: sum(min(deg[a], deg[b]) >= d for a, b in g)
            high = sum(a >= k-1 for a in deg) > k
            easy = above(k-1) >= comb(k, 2)
            j = min(limit, max(0, above(k-2) - z0))
            get = lambda a: bool((a >> i) & 1)
            f = get(union) or any(map(get, first))

            def gate(l, prev):
                return get(first[l]) and all(prev[:l])

            def answer(prev):
                return (get(union) and all(prev)) or any(gate(l, prev) for l in range(q))

            inv = []
            r = 0
            for l in range(q):
                bit = gate(l, inv)
                inv.append(not bit)
                r = 2*r + int(bit)
            assert answer(inv) == f
            args = c, q, high, easy, j, gate, answer
            assert splice(*args) == (limit+r if high else j, f)
            rows += 1
    print("Concrete circuit rows", rows)


if __name__ == "__main__":
    control()
    concrete()
