"""Exact finite controls for projection.md. No external dependencies."""
from collections import Counter
from functools import reduce
from itertools import combinations, permutations, product
from math import prod
from operator import and_, or_


def table(count):
    """Pack the full Boolean cube in parallel, least significant variable first."""
    mask = (1 << (1 << count)) - 1
    return mask, [mask // ((1 << (1 << i)) + 1) << (1 << i) for i in range(count)]


def graphs(w):
    k = (w + 1) // 2
    p = w - k + 3
    a = p // 4
    b = p - 2 * a
    d = a * b
    one, bits = table(2 * d)
    hit = reduce(or_, (bits[i] & bits[d+i] for i in range(d)))
    # From A to B to C to A. Use (i, j) and (j, i) consistently.
    arc = {}
    for i in range(a):
        arc[a + b + i, i] = one
        for j in range(b):
            arc[i, a+j] = bits[b*i+j]
            arc[a+j, a+b+i] = bits[d+b*i+j]
    assert len(set(arc.values()) - {one}) == 2 * d
    assert len({tuple(sorted(e)) for e in arc}) == len(arc)
    adj = lambda u, v: arc.get((u, v), 0)
    stars = reduce(or_, (reduce(and_, (adj(u, v) for v in range(p) if v != u))
                         for u in range(p)))
    cycles = reduce(or_, (adj(u, v) & adj(v, t) & adj(t, u)
                          for u, v, t in permutations(range(p), 3)))
    assert stars == 0 and cycles == hit
    edge = {(u, v): one if v >= p else adj(u, v) | adj(v, u)
            for u, v in combinations(range(w), 2)}
    cliques = [reduce(and_, (edge[e] for e in combinations(S, 2)))
               for S in combinations(range(w), k)]
    assert len([t for t in cliques if t]) == d
    assert reduce(or_, cliques) == hit
    print(f"w={w} k={k} parts={a},{b},{a} d={d} assignments={1 << (2*d)}")


def tensors(d):
    n = 1 << d
    index = range(n)
    # The inverse tensor is zero if a local pair is 00, otherwise its
    # sign is the parity of the number of local pairs of type 11.
    dual = [[(-1)**((x & y).bit_count()) if x | y == n-1 else 0
             for y in index] for x in index]
    for x, z in product(index, repeat=2):
        assert sum(dual[y][z] for y in index if not x & y) == (x == z)
    assert sum(dual[x][y] for x, y in product(index, repeat=2) if x & y) == 1-n
    if d == 1:
        for u, v in product(range(4), repeat=2):
            assert abs(sum(dual[x][y] for x, y in product(index, repeat=2)
                           if (u >> x) & (v >> y) & 1)) <= 1
    print(f"d={d} inverse and pairing={1-n}")


def sweep(d, dual):
    """Deliberately reconverge a positive signal and its complement."""
    gates = []

    def put(op, *args):
        gates.append((op, *args))
        return 2*d + len(gates) - 1

    hits = [put("and", i, d+i) for i in range(d)]
    shared = reduce(lambda i, j: put("or", i, j), hits)
    # (shared AND first) OR (shared AND NOT first) = shared.
    out = put("or", put("and", shared, hits[0]),
              put("and", shared, put("not", hits[0])))
    terms = {frozenset([out]): 1}
    budget = 1
    for g in reversed(range(2*d, out+1)):
        op, *args = gates[g-2*d]
        if dual:
            op = {"or": "and", "and": "or", "not": "not"}[op]
        if op == "and":
            update = [(1, args)]
        elif op == "or":
            update = [(1, [args[0]]), (1, [args[1]]), (-1, args)]
        else:
            update = [(1, []), (-1, args)]
        budget *= len(update)
        merged = Counter()
        for term, value in terms.items():
            if g in term:
                for scale, extra in update:
                    merged[(term - {g}).union(extra)] += scale * value
            else:
                merged[term] += value
        terms = {t: c for t, c in merged.items() if c}
        assert len(terms) <= sum(map(abs, terms.values())) <= budget
    for bits in product(range(2), repeat=2*d):
        hit = any(bits[i] and bits[i+d] for i in range(d))
        assert sum(c * prod(bits[i] ^ dual for i in t) for t, c in terms.items()) == (hit ^ dual)
    print(f"sweep d={d} dual={dual} gates={len(gates)} "
          f"support={len(terms)} mass={sum(map(abs, terms.values()))} cap={budget}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for vertices in range(5, 12):
        graphs(vertices)
    for pairs in range(1, 7):
        tensors(pairs)
    for flag in [False, True]:
        sweep(5, flag)
