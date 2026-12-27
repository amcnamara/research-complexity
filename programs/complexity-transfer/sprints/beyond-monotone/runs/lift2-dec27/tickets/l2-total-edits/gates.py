"""Batch replay of the monotone continuation on K5 for two total budgets.

Each wire is a bit vector across examples. Free-edge locations and input
witnesses never enter the gate computation. See checks.md for the covers.
"""

from functools import reduce
from itertools import combinations, product
from operator import and_, or_


V = range(5)
EDGES = tuple(combinations(V, 2))
E = range(len(EDGES))
INC = [[i for i in E if v in EDGES[i]] for v in V]
MASK = [sum(1 << i for i in ids) for ids in INC]
TUPLES = [[a for a in range(1 << len(E)) if a & mask == a] for mask in MASK]
PORTS = {(v, i, bit): [k for k, t in enumerate(TUPLES[v]) if (t >> i) & 1 == bit]
         for v in V for i in INC[v] for bit in range(2)}


def pack(words):
    """Independent examples supplied as predicates on (vertex, address tuple)."""
    table = [[0] * 16 for _ in V]
    n = 0
    for accepts in words:
        bit = 1 << n
        for v in V:
            for k, t in enumerate(TUPLES[v]):
                if accepts(v, t):
                    table[v][k] |= bit
        n += 1
    return table, (1 << n) - 1


def all_bob():
    for slopes in range(1 << len(E)):
        for rhs in range(32):
            if rhs.bit_count() % 2:
                yield lambda v, t: (t & slopes).bit_count() % 2 == (rhs >> v) & 1


def one_singleton(w):
    """Dominate every nonempty negative with singleton row w.

    Allow every tuple incompatible with w. On compatible tuples impose
    the adjusted internal equation. The four adjusted right sides sum to one.
    """
    inside = [i for i in E if i not in INC[w]]
    mask = MASK[w]
    for selector in range(1 << len(inside)):
        slopes = sum(1 << i for k, i in enumerate(inside) if (selector >> k) & 1)
        for rhs in range(32):
            if (rhs >> w) & 1 or rhs.bit_count() % 2 == 0:
                continue
            for a in TUPLES[w]:
                def accepts(v, t):
                    if v == w:
                        return t == a
                    if (a ^ t) & mask & MASK[v]:
                        return True
                    return (t & slopes).bit_count() % 2 == (rhs >> v) & 1
                yield accepts


def endpoint(rows, v, i, bit):
    return reduce(or_, (rows[v][k] for k in PORTS[v, i, bit]))


def permissions(rows):
    return [tuple(endpoint(rows, u, i, bit) & endpoint(rows, v, i, bit)
                  for bit in range(2)) for i, (u, v) in enumerate(EDGES)]


def join(p, q):
    return (p[0] & q[0]) | (p[1] & q[1]), (p[0] & q[1]) | (p[1] & q[0])


def restrict(rows, perm, groups, guess, ones):
    keep = list(perm)
    allowed = ones
    for group, target in zip(groups, guess, strict=True):
        prefix = [(ones, 0)]
        suffix = [(ones, 0)]
        for i in group:
            prefix.append(join(prefix[-1], perm[i]))
        for i in reversed(group):
            suffix.append(join(suffix[-1], perm[i]))
        allowed &= prefix[-1][target]
        for t, i in enumerate(group):
            others = join(prefix[t], suffix[len(group) - 1 - t])
            keep[i] = tuple(perm[i][a] & others[target ^ a] for a in range(2))
    return [[reduce(and_, (keep[i][(t >> i) & 1] for i in INC[v]), port & allowed)
             for t, port in zip(TUPLES[v], rows[v], strict=True)] for v in V]


# For each tuple, precompute the four fixed locations of the neighboring ORs.
SUPPORT = [[[(sum(EDGES[i]) - v, i, (t >> i) & 1) for i in INC[v]]
            for t in TUPLES[v]] for v in V]


def prune(rows, w, k):
    active = rows[w][k]
    state = [[bit & active if v != w or j == k else 0 for j, bit in enumerate(row)]
             for v, row in enumerate(rows)]
    for _ in range(16 * len(V)):
        neigh = {loc: endpoint(state, *loc) for loc in PORTS}
        new = [[reduce(and_, (neigh[key] for key in support), x)
                for x, support in zip(state[v], SUPPORT[v], strict=True)] for v in V]
        if new == state:
            break
        state = new
    return reduce(and_, (reduce(or_, row) for row in state))


def pinned(rows, ones):
    passed = ones
    for w in V:
        ok = 0
        for k, bit in enumerate(rows[w]):
            if bit:
                ok |= prune(rows, w, k)
        passed &= ok
        if not passed:
            break
    return passed


def coloring(batch, groups):
    rows, ones = batch
    perm = permissions(rows)
    passed = 0
    for guess in product(range(2), repeat=len(groups)):
        filtered = restrict(rows, perm, groups, guess, ones)
        passed |= pinned(filtered, ones)
    return passed


def replay():
    positives = pack((lambda v, t: t == a & MASK[v]) for a in range(1 << len(E)))
    negatives = pack(all_bob())
    baseline = coloring(negatives, [])
    assert baseline
    print("b=5, Bob columns passing the blank coloring", baseline.bit_count())
    # Leave a 5-cycle uncolored. No exceptional set J on either budget.
    groups = [(i,) for i, (u, v) in enumerate(EDGES) if (v - u) % 5 in (2, 3)]
    assert len(groups) == 5
    assert coloring(positives, groups) == positives[1]
    assert coloring(negatives, groups) == 0
    print("b=5, all raw Alice and raw Bob", positives[1].bit_length(),
          negatives[1].bit_length())
    count = 0
    for w in V:
        # Remove two internal edges of the remaining K4. Each color
        # includes two more edges whose values are forced by w.
        internal = [i for i in E if i not in INC[w]]
        groups = [[internal[j]] + INC[w][j::2] for j in range(2)]
        assert coloring(positives, groups) == positives[1]
        batch = pack(one_singleton(w))
        assert batch[1].bit_length() == 8192
        assert coloring(batch, groups) == 0
        count += batch[1].bit_length()
    print("b=4, Alice words per coloring and total negative upper bounds",
          positives[1].bit_length(), count)


if __name__ == "__main__":
    replay()
