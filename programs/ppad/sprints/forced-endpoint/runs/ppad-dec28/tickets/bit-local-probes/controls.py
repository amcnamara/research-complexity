"""Finite matching orbits, padding controls and row-dependent mask tests."""
from collections import Counter
from itertools import permutations, product
from math import factorial

M = 8
V = tuple(range(M))
NONCORE = V[2:]
ZERO = ((), "0")
ONE = ((), "1")


def read(i):
    return ((i,), "01")


def move(word, perm):
    def side(rows):
        result = [None]*M
        for i, (names, table) in enumerate(rows):
            result[perm[i]] = tuple(perm[j] for j in names), table
        return tuple(result)
    return tuple(side(rows) for rows in word)


def guard(word):
    s, p = word
    zeros = [i for i in V if set(p[i][1]) == {"0"}]
    return 2*len(zeros) >= M and (len(zeros) == M or any(set(s[i][1]) == {"1"} for i in zeros))


def edges(word):
    """Verify the complete mutual graph on these eight-bit printed fixtures."""
    def apply(rows, x):
        return tuple(int(table[sum(x[j] << k for k, j in enumerate(reversed(names)))])
                     for names, table in rows)
    s, p = word
    data = list(product((0, 1), repeat=M))
    nxt = {x: apply(s, x) for x in data}
    prv = {y: apply(p, y) for y in data}
    origin = data[0]
    assert prv[origin] == prv[nxt[origin]] == origin != nxt[origin]
    pairs = {(x, y) for x, y in nxt.items() if prv[y] == x}
    ends = ({x for x, _ in pairs} ^ {y for _, y in pairs}) - {origin}
    colours = {v[0] for v in ends}
    if guard(word) and len(colours) == 1:
        assert colours == {int(s[0][1][0])}
    return pairs, colours


def matchings(v):
    if not v:
        yield ()
        return
    i = v[0]
    for q in v[1:]:
        for rest in matchings(tuple(j for j in v if j not in (i, q))):
            yield ((i, q),) + rest


def group(pairs):
    for order in permutations(pairs):
        for flips in product((False, True), repeat=len(pairs)):
            perm = list(V)
            for (a, b), (i, j), switch in zip(pairs, order, flips):
                perm[a], perm[b] = (j, i) if switch else (i, j)
            yield tuple(perm)


def match_test():
    seen = set()
    sizes = Counter()
    for pairs in matchings(NONCORE):
        s = [ONE, ZERO] + [ZERO]*6
        p = (ZERO,)*M
        for i, j in pairs:
            s[i], s[j] = read(j), read(i)
        match = tuple(s), p
        assert guard(match) and edges(match)[1] == {1}
        seen.add(match)
        g = list(group(pairs))
        assert len(set(g)) == 48 and all(move(match, h) == match for h in g)
        i, j = pairs[0]
        for edits, size in (({0: ((i,), "10")}, 6), ({i: read(i), j: read(j)}, 3),
                            ({i: read(pairs[1][0])}, 24)):
            changed = tuple(edits.get(v, s[v]) for v in V), p
            assert edges(changed)[1] == {1}
            orbit = {move(changed, h) for h in g}
            assert len(orbit) == size
            sizes[size] += 1
    assert len(seen) == 15
    return len(seen), sizes


def pad_test():
    count = 0
    for b, switch in product((0, 1), repeat=2):
        # Zero extension of the paired-endpoint control, including its mixed switch.
        s = [((1,), str(b)+str(b ^ switch)), read(1), ONE, ZERO]+[ZERO]*4
        p = [((1,), "0"+str(b)), read(1), ZERO, ((1, 3), "0001")]+[ZERO]*4
        word = tuple(s), tuple(p)
        pairs, colours = edges(word)
        assert guard(word) and len(pairs) == 2
        assert colours == ({0, 1} if switch else {b})
        count += 1
    return count


def path_test():
    # Six-coordinate components on eight coordinates test syntax at a
    # smaller ratio than the asymptotic counting comparison.
    d = len(NONCORE)-1
    a = (d-1).bit_length()
    K = 2**a
    top, full = 2*K, 4*K-1
    A = [2*K-1] + list(range(1, d))
    B = [A[0]] + [K+j-2 for j in range(2, d)]
    assert len(set(A + B[1:])) == 2*d-2

    def meet(u, v):
        for j in range(1, d):
            if {u, v} == {B[j-1], A[j]}:
                return full if j == d-1 else B[j]
        return full if u & v & top else 0

    failures = [(u, v) for u, v in product(range(full+1), repeat=2)
                if (meet(u, v) ^ (u & v)) & top]
    assert failures == sorted([(B[-1], A[-1]), (A[-1], B[-1])])
    patterns = [tuple(v >> bit & 1 for v in A) for bit in reversed(range(a+2))]
    assert len(set(patterns)) == a+2 and not any(patterns[0])
    assert all(pattern[0] for pattern in patterns[1:])

    def path(order, pattern, red):
        s = [ONE, ZERO] if red else [ZERO, ONE]
        s += [ZERO]*6
        for i, j, bit in zip(order, order[1:], pattern):
            s[i] = (i, j), "011"+str(bit)
        s[order[-1]] = read(order[-1])
        return tuple(s), (ZERO,)*M

    totals = []
    for red in (False, True):
        template = [path(NONCORE, p, red) for p in patterns]
        graph = [edges(x) for x in template]
        assert all(g == graph[0] for g in graph) and graph[0][1] == {int(red)}
        words = set()
        charge = Counter()
        for order in permutations(NONCORE):
            for base, pattern in zip(template, patterns):
                y = path(order, pattern, red)
                assert y == move(base, (0, 1)+order)
                words.add(y)
            masks = dict(zip(order, A))
            for first in (order[:2], order[1::-1]):
                z = meet(masks[first[0]], masks[first[1]])
                for i in order[2:-1]:
                    z = meet(z, masks[i])
                assert z == full
            charge[(frozenset(order[:2]), order[2:-1])] += 1
        assert len(words) == len(patterns)*factorial(len(NONCORE))
        assert set(charge.values()) == {2}
        totals.append((len(words), len(charge)))
    return totals


if __name__ == "__main__":
    print("Matchings and orbit counts", match_test())
    print("Padded paired controls", pad_test())
    print("Path words and unordered start keys per colour", path_test())
