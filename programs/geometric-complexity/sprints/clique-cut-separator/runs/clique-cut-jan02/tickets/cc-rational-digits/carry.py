"""Low-bit checks of mixed literal products. All tests use integer arithmetic."""
from itertools import combinations, product
from random import Random


def cliques(n, edges):
    """The odd entries have to be a disjoint union of complete blocks."""
    nbr = {i: {i} for i in range(n)}
    for i, j in edges:
        nbr[i].add(j)
        nbr[j].add(i)
    if any(nbr[i] != nbr[j] for i, j in edges):
        return None
    return sorted({tuple(sorted(S)) for S in nbr.values() if len(S) > 1})


def choices(A, second):
    """Candidates B inside A from the triangle majorities."""
    sets = {frozenset(), frozenset(A)}
    sets.update(frozenset(A)-{i} for i in A)
    for i, j, k in combinations(A, 3):
        # A positive triple contains at least two members. Try one in and
        # one out. For this guess majority equals the remaining bit.
        if not sum(e in second for e in combinations((i, j, k), 2)) % 2:
            continue
        for a, b in ((i, j), (j, i), (i, k), (k, i), (j, k), (k, j)):
            T = {a}
            for x in A:
                if x in (a, b):
                    continue
                if sum(e in second for e in combinations(sorted([a, b, x]), 2)) % 2:
                    T.add(x)
            sets.add(frozenset(T))
        # A witness pair might not lie in this triple when all three are in.
    for B in sets:
        if len(B) == 1:
            continue
        def cut(i, j):
            return (tuple(sorted((i, j))) in second) ^ (i in B and j in B)
        if all((cut(A[0], i) ^ cut(A[0], j)) == cut(i, j)
               for i, j in combinations(A[1:], 2)):
            yield B


def components(n, M, multi=False):
    """Read one level with the no-deletion promise, returning both signs."""
    active = cliques(n, [e for e in M if M[e] % 2])
    assert active is not None and all(len(A) >= 3 for A in active)
    div = {e: x//2 for e, x in M.items()}
    second = {e for e, x in div.items() if x % 2}
    terms = set()
    for A in active:
        # See only the update of one block. A next term meeting its
        # exterior is detected by the common outside neighbor.
        S = set(A)
        outer = {i: {j for j in range(n) if j not in S and
                     tuple(sorted((i, j))) in second} for i in A}
        extra = set()
        if any(outer.values()):
            extra = {(i, j) for i, j in combinations(A, 2) if outer[i] & outer[j]}
        elif multi:
            x, y, z = A[:3]
            if sum(e in second for e in combinations((x, y, z), 2)) % 2:
                extra.update(combinations(A, 2))
        else:
            good = [B for B in choices(A, second) if len(B) != len(A)-1]
            assert len(good) == 1
            extra.update(combinations(sorted(good[0]), 2))
        i = A[0]
        t = [0]*n
        t[i] = 1
        for j in A[1:]:
            t[j] = -1 if ((i, j) in second) ^ ((i, j) in extra) else 1
        terms.update((tuple(t), tuple(-v for v in t)))
        for e in combinations(A, 2):
            a, b = e
            assert ((t[a]*t[b] == -1) ^ (e in extra)) == (e in second)
            div[e] += int(t[a]*t[b] == -1)
    return div, terms


def replay(n, weights, multi=False):
    pairs = list(combinations(range(n), 2))
    M = {e: 0 for e in pairs}
    for j, layer in enumerate(weights):
        for t in layer:
            for a, b in pairs:
                M[a, b] += (1 << j)*t[a]*t[b]
    rng = Random(1974)
    for e, v in M.items():
        pad = rng.getrandbits(512)
        M[e] = (pad+max(0, v))-(pad+max(0, -v))
    for layer in weights:
        M, proposed = components(n, M, multi)
        assert all(t in proposed for t in layer) and len(proposed) == 2*len(layer)
    assert not any(M.values())
    return sum(map(len, weights))


def exhaustive():
    cnt = ambiguity = 0
    for n in range(3, 9):
        A = tuple(range(n))
        signs = list(combinations(A, 2))
        for bits in product((0, 1), repeat=n):
            B = frozenset(i for i, b in enumerate(bits) if b)
            if len(B) == 1:
                continue
            # Use a true polarity cut, including empty or full support.
            flip = {i for i in A if (i+len(B)) % 3 == 0}
            bad = {e for e in signs if (len(set(e) & flip) == 1) ^
                   (e[0] in B and e[1] in B)}
            sols = set(choices(A, bad))
            if len(B) >= n-1:
                assert sols == {frozenset(A)} | {frozenset(A)-{i} for i in A}
                ambiguity += 1
            else:
                assert sols == {B}
            cnt += 1
    return cnt, ambiguity


def test():
    rng = Random(45)
    n = 24

    def block(U):
        return tuple(rng.choice((-1, 1)) if i in U else 0 for i in range(n))

    # Equal lengths, arbitrary signed regroupings in every digit and holes.
    layers = []
    for j in range(220):
        order = rng.sample(range(n), n)
        layers.append([block(order[k:k+6]) for k in range(0, 24, 6)] if j % 17 else [])
    a = replay(n, layers, True)
    # A chain of nested deletions by two, interleaved with nonnested changes.
    layers = []
    for j in range(35):
        order = rng.sample(range(n), n)
        for k in (15, 13, 9, 5):
            layers.append([block(order[:k])])
    b = replay(n, layers)
    return a, b


def collision():
    checks = 0
    for n in range(4, 20):
        for p in range(n):
            for i, j in combinations(range(n), 2):
                cross = p in (i, j)
                left = (1-2*cross)+2
                right = 1+2*int(not cross)
                assert left == right
            for s in range(n):
                for x in (0, 1):
                    def g(u):
                        return (u-1)*(u-2)//2
                    assert g(s+1-x)+2*g(s+x) - (g(s+x)+2*g(s)) == s-1
                    checks += 1
    return checks


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    print("deletion collision readings", collision())
    print("majority families, ambiguous", *exhaustive())
    print("recovered terms, equal-sized and variable", *test())
