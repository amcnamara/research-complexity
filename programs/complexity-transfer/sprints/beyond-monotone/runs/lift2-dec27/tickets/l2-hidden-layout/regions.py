"""Bit-parallel tests of affine messages and crossing masks on every port word of C4."""
from functools import reduce
from itertools import product
from operator import and_, or_

CUBE = 1 << 16
ALL = (1 << CUBE) - 1
VERTICES = range(4)
EDGES = range(4)
INC = [(1 << u) | (1 << ((u-1) % 4)) for u in VERTICES]


def intersect(seq):
    return reduce(and_, seq, ALL)


def union(seq):
    return reduce(or_, seq, 0)


def sub(mask):
    return [i for i in range(16) if i & mask == i]


def partitions(n):
    if not n:
        yield []
        return
    last = 1 << (n-1)
    for rest in partitions(n-1):
        yield rest + [last]
        for i in range(len(rest)):
            yield rest[:i] + [rest[i] | last] + rest[i+1:]


def boundary(block):
    return reduce(int.__xor__, (INC[i] for i in VERTICES if block >> i & 1), 0)


def raw_lists():
    bits = [(ALL // ((1 << (1 << j)) + 1)) << (1 << j) for j in range(16)]
    return [dict(zip(sub(mask), bits[4*u:4*u+4])) for u, mask in enumerate(INC)]


def hull(rows):
    # Any three distinct points of the binary plane fill it.
    return [{a: val | intersect(r[b] for b in r if b != a) for a, val in r.items()}
            for r in rows]


def assignments(rows, vertices=15):
    return [intersect(rows[u][j & INC[u]] for u in VERTICES if vertices >> u & 1)
            for j in range(16)]


def covers(rows):
    # For each slope pattern use actual addressed tables and fixed odd charge.
    result = []
    for s in range(16):
        covered = 0
        for offsets in range(16):
            valid = ALL
            for u in VERTICES:
                rhs = ((offsets & INC[u]).bit_count() & 1) ^ (u == 0)
                for a, val in rows[u].items():
                    if ((s & a).bit_count() & 1) != rhs:
                        valid &= ~val
            covered |= valid
        result.append(covered)
    return result


def consistent(rows):
    x = hull(rows)
    for _ in range(16):
        new = []
        for u in VERTICES:
            def possible(a):
                ok = x[u][a]
                for v in ((u + 1) % 4, (u - 1) % 4):
                    ok &= union(val for b, val in x[v].items() if not ((a ^ b) & INC[u] & INC[v]))
                return ok
            new.append({a: possible(a) for a in x[u]})
        if new == x:
            break
        x = new
    assert hull(x) == x
    return x


def messages(rows, size):
    # Use singleton regions. Every subset of their stars up to size 'size'
    # can serve as an interface, independent of the region used in a round.
    sets = sorted({s for mask in INC for s in sub(mask) if s.bit_count() <= size})
    states = [(i, a) for i in sets for a in sub(i)]
    alive = dict.fromkeys(states, ALL)
    tests = {}
    for d in range(16):
        for val in sub(d):
            for u in VERTICES:
                tests[u, d, val] = union(x for t, x in rows[u].items() if not (t ^ val) & d & INC[u])
    terms = {}
    for i, a in states:
        terms[i, a] = []
        for u, j, k in product(VERTICES, sets, sets):
            d = i | j | k
            terms[i, a].append([(tests[u, d, v], (j, j & v), (k, k & v))
                                for v in sub(d) if (v & i) == a])
    for it in range(len(states)+1):
        nxt = {t: alive[t] & intersect(union(f & alive[l] & alive[r] for f, l, r in req)
                                       for req in terms[t]) for t in states}
        if nxt == alive:
            return it, len(states), nxt[0, 0]
        alive = nxt
    raise AssertionError("not stable")


def templates(rows):
    sol = {s: assignments(rows, s) for s in range(1, 16)}
    witness = covers(rows)
    count = 0
    for parts in partitions(4):
        cross = union(boundary(block) for block in parts)
        feasible = intersect(union(sol[block]) for block in parts)
        for signal in sub(cross):
            even, odd = ALL, 0
            for block in parts:
                chosen = signal & boundary(block)
                z, o = [union(sol[block][a] for a in range(16)
                              if ((a & chosen).bit_count() & 1) == b) for b in range(2)]
                even, odd = (even & z) | (odd & o), (even & o) | (odd & z)
            matching = union(witness[s] for s in range(16) if (s & cross) == signal)
            assert (ALL ^ even) == ((ALL ^ feasible) | matching)
            count += 1
    return count


def run():
    raw = raw_lists()
    before = hull(raw)
    after = consistent(raw)
    assert after == consistent(after)
    pos = union(assignments(raw))
    aff = union(assignments(before))
    assert assignments(before) == assignments(after)
    assert aff == ALL ^ union(covers(raw))
    assert not pos & ~aff
    checks = 0
    for flip in range(16):
        def translate(rows):
            return [{a: row[a ^ (flip & INC[u])] for a in row} for u, row in enumerate(rows)]
        assert translate(after) == consistent(translate(raw))
        checks += 1
    print("cube", CUBE, "positive", pos.bit_count(), "affine", aff.bit_count(), "swaps", checks)
    for size in (1, 2):
        rounds, states, ok = messages(after, size)
        assert not aff & ~ok
        if size == 2:
            assert aff == ok
        print("interface size", size, "rounds", rounds, "states", states, "accepted", ok.bit_count())
    print("template comparisons", (templates(before) + templates(after)) * CUBE)


if __name__ == "__main__":
    run()
