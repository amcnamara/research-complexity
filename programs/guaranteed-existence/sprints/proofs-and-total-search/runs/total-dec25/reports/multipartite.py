"""Expand signed literal lists on small multipartite orientations, checking all inputs."""
from collections import Counter
from functools import cache
from itertools import chain, combinations, permutations, product

ONE = {frozenset(): 1}


def cube(*edges):
    return {frozenset(edges): 1}


def add(*lists):
    total = Counter()
    for terms in lists:
        total.update(terms)
    return {w: c for w, c in total.items() if c}


def neg(terms):
    return {w: -c for w, c in terms.items()}


def times(*lists):
    result = ONE
    for terms in lists:
        total = Counter()
        for a, b in product(result, terms):
            if all((j, i) not in a for i, j in b):
                total[a | b] += result[a] * terms[b]
        result = {w: c for w, c in total.items() if c}
    return result


def vertices(G):
    return tuple(chain.from_iterable(G))


def part(G, v):
    return next(A for A in G if v in A)


def star(G, v):
    return frozenset((v, z) for z in vertices(G) if z not in part(G, v))


def sources(G, w):
    return [v for v in vertices(G) if star(G, v) <= w]


@cache
def cycles(G):
    out = set()
    for k in (3, 4):
        for p in permutations(vertices(G), k):
            if k == 4 and (p[2] not in part(G, p[0]) or p[3] not in part(G, p[1])):
                continue
            edges = frozenset(zip(p, p[1:] + p[:1]))
            if all(j not in part(G, i) for i, j in edges):
                out.add(edges)
    return out


def cyclic(G, w):
    return any(h <= w for h in cycles(G))


@cache
def groups(G):
    # Source set exactly I, excluding the empty source set.
    out = {}
    for A in G:
        for k in range(1, len(A)+1):
            for I in combinations(A, k):
                out[I] = times(*(cube(*star(G, v)) if v in I else
                                 add(ONE, neg(cube(*star(G, v)))) for v in A))
    return out


def winner(G):
    return add(*groups(G).values())


@cache
def pair(A, U):
    # Earliest full row, else latest first loss, ties by row order.
    def prefix(v, j):
        return cube(*((v, u) for u in U[:j]))

    pieces = []
    for i, r in enumerate(A):
        pieces.append(times(prefix(r, len(U)),
                            *(add(ONE, neg(prefix(v, len(U)))) for v in A[:i])))
        for j, u in enumerate(U):
            base = times(prefix(r, j), cube((u, r)))
            lengths = {v: j + int(h > i) for h, v in enumerate(A) if h != i}

            def rest(skip=None):
                return times(*(add(ONE, neg(prefix(v, d)))
                               for v, d in lengths.items() if v != skip))

            pieces.append(times(base, rest(), cube(*((u, v) for v in A))))
            for h, v in enumerate(A):
                if v == r:
                    continue
                first = cube((v, u), *((u, z) for z in A[:h]))
                for l in range(j):
                    pieces.append(times(base, rest(v), first, prefix(v, l), cube((U[l], v))))
    return add(*pieces)


def attach(H, U, old):
    # A winning old vertex r either stays a source or has a first new blocker i.
    pieces = []
    for w, c in old.items():
        if cyclic(H, w):
            pieces.append({w: c})
            continue
        r = sources(H, w)[0]
        A = part(H, r)
        outside = tuple(z for z in vertices(H) if z not in A)
        pieces.append(times({w: c}, cube(*((r, x) for x in U))))
        for h, i in enumerate(U):
            guard = times({w: c}, cube((i, r), *((r, x) for x in U[:h])))
            for mask, weight in pair(A, U).items():
                base = times(guard, {mask: weight})
                if not base:
                    continue
                if cyclic((A, U), mask):
                    pieces.append(base)
                    continue
                v = sources((A, U), mask)[0]
                pieces.append(times(base, cube(*((v, z) for z in outside))))
                for l, z in enumerate(outside):
                    fail = times(base, cube((z, v), *((v, x) for x in outside[:l])))
                    if v in U:
                        pieces.append(fail)
                    else:
                        pieces.extend(times(fail, cube(e)) for e in ((i, z), (z, i)))
    return add(*pieces)


@cache
def deficit(G):
    if len(G) == 1:
        return {}
    if len(G) <= 3:
        base = pair(*G[:2])
        if len(G) == 3:
            base = attach(G[:2], G[2], base)
        return times(base, add(ONE, neg(winner(G))))
    mid = len(G)//2
    B, R = G[:mid], G[mid:]
    terms = [deficit(R)]
    for I, u in groups(B).items():
        terms.append(times(u, add(deficit(R+(I,)), neg(deficit(R)))))
    for J, v in groups(R).items():
        terms.append(times(v, deficit(B+(J,))))
        for I, u in groups(B).items():
            terms.append(neg(times(u, v, deficit((I, J)))))
    return add(*terms)


def verify(G, terms, expect_deficit):
    edges = [(x, y) for A, B in combinations(G, 2) for x, y in product(A, B)]
    index = {e: 1 << k for k, e in enumerate(edges)}
    values = [0] * (1 << len(edges))
    for w, c in terms.items():
        assert cyclic(G, w) or (not expect_deficit and sources(G, w))
        yes = sum(index.get(e, 0) for e in w)
        no = sum(index.get((j, i), 0) for i, j in w)
        assert (yes & no) == 0 and (yes | no).bit_count() == len(w)
        free = (len(values)-1) ^ (yes | no)
        sub = free
        while True:
            values[yes | sub] += c
            if not sub:
                break
            sub = (sub-1) & free
    if expect_deficit:
        stars = [(sum(index.get(e, 0) for e in star(G, v)),
                  sum(index.get((j, i), 0) for i, j in star(G, v))) for v in vertices(G)]
        for x, value in enumerate(values):
            assert value == int(not any(x & a == a and not x & b for a, b in stars))
    else:
        assert min(values) == max(values) == 1
    return len(values), len(terms), sum(map(abs, terms.values()))


def main():
    for sizes in ((1, 1), (2, 2), (2, 2, 2), (2, 2, 1, 1), (2, 1, 1, 1, 1),
                  (1,)*6, (5, 1, 1, 1), (3, 2, 1, 1)):
        it = iter(range(sum(sizes)))
        G = tuple(tuple(next(it) for _ in range(k)) for k in sizes)
        H = G[1:]
        old = add(deficit(H), winner(H))
        joint = verify(G, attach(H, G[0], old), False)
        print(sizes, "attach", joint, "deficit", verify(G, deficit(G), True))
    # Two isolated classes with all four cross-arcs forming a directed cycle.
    B, R = (0, 1), (2, 3)
    w = frozenset(((0, 2), (2, 1), (1, 3), (3, 0)))
    D = lambda I, J: int(not sources((I, J), w))
    assert D(B, R) == 1
    assert D(B[:1], R) + D(B, R[:1]) - D(B[:1], R[:1]) == 0
    assert D(B, R) + D(B, R) == 2


if __name__ == "__main__":
    main()
