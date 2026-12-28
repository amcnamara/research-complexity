"""Routing and both endpoint orientations for routing.md."""
from itertools import combinations
from examples import augment, bits, rank, vector


def settings(N, mask):
    # Forward bitonic sorting, descending on the final full list.
    v = mask
    layers = []
    j = N.bit_length()-1
    for k in range(1, j+1):
        for t in range(k-1, -1, -1):
            perm = list(range(N))
            for i in range(N):
                p = i ^ (1 << t)
                if p < i:
                    continue
                up = i >> k & 1
                if (v >> i & 1) == up and (v >> p & 1) != up:
                    v ^= 1 << i | 1 << p
                    perm[i], perm[p] = p, i
            layers.append(perm)
    assert v == (1 << mask.bit_count())-1
    assert len(layers) == j*(j+1)//2
    return list(reversed(layers))


def routes():
    count = 0
    for N in (1, 2, 4, 8, 16):
        for mask in range(1 << N):
            v = list(range(N))
            for perm in settings(N, mask):
                v = [v[i] for i in perm]
            assert vector(i for i, a in enumerate(v) if a < mask.bit_count()) == mask
            count += 1
    print("reversed indicator routes", count)


def endpoints():
    # h=2, d0=2, duplicated unit matrix. Add one gap direction.
    # Tiny orders exercise only the finite substitution, not the scaling.
    old = [1, 2, 2, 4, 8]
    designated = [4, 8, 16, 1]
    n, N, h, g = 6, 8, 2, 2
    a = old+[16, 0, 0]
    l = len(settings(N, 0))
    T = N*(l+1)
    P = h+T+2
    r = P+g+1
    q = 2*P+g
    dim = h+g+1

    def axis(level, s):
        return 1 << (dim+level*N+s)

    columns = [axis(0, s) ^ label for s, label in enumerate(a)]
    choices = {}
    reversals = [t for k in range(1, N.bit_length()) for t in range(k-1, -1, -1)][::-1]
    for i, t in enumerate(reversals, 1):
        for s in range(N):
            for u in (s, s ^ (1 << t)):
                choices[i, s, u] = len(columns)
                columns.append(axis(i, s) ^ axis(i-1, u))
    slots = len(columns)
    columns.extend(axis(l, s) for s in range(N))
    assert len(columns) == 2*T
    columns.extend([1 << (dim+T+i) for i in (0, 0, 1, 1)])
    columns.extend([0]*(2*h+g))
    assert len(columns) == q
    big = augment(columns+designated)
    full = len(big)//2
    highs = vector(range(4*r+1, len(big)))
    vars0 = vector(range(q)) | vector(range(2*r, len(big)))
    tpos = 2*r-1
    target = big[tpos]
    f = big[q:tpos]

    def positive(word):
        assert not word & ~vars0
        active = [big[i] for i in bits(word)]
        assert len(active) == P+2*r+1
        assert rank(active+f) == full
        assert rank(active+[target]) == len(active)

    checks = 0
    for subset in combinations(range(N), n):
        layers = settings(N, vector(subset))
        labels = list(range(N))
        common = highs | vector(range(N)) | 1 << (2*T) | 1 << (2*T+2)
        for i, perm in enumerate(layers, 1):
            common |= vector(choices[i, s, u] for s, u in enumerate(perm))
            labels = [labels[u] for u in perm]
        active_block = vector(slots+s for s in subset)

        def place(x, pad):
            z = x | (pad << len(old))
            return common | vector(slots+s for s, i in enumerate(labels) if z >> i & 1)

        for x in (3, 5):
            # Both orientations are positive. The negatives are their
            # complements. Compare with the restricted false inputs by
            # changing only the extra slot in the active block.
            y = x ^ 31
            ordinary = place(x, 0)
            opposite = vars0 ^ place(y, 1)
            positive(ordinary)
            positive(opposite)
            for small, large in ((place(y, 0), vars0 ^ opposite),
                                 (vars0 ^ place(x, 1), vars0 ^ ordinary)):
                assert small & large == small
                assert (small ^ large).bit_count() == 1
                assert not (small ^ large) & ~active_block
            assert ordinary & active_block == opposite & active_block
            assert (ordinary ^ opposite) & ~active_block == vars0 & ~active_block
            for word in range(32):
                assert place(word, 0) & active_block == (vars0 ^ place(31 ^ word, 1)) & active_block
                assert not (place(word, 0) ^ ordinary) & ~active_block
            checks += 1
    print("augmented routing pairs with a gap increase", checks)


if __name__ == "__main__":
    routes()
    endpoints()
