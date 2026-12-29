"""Small ordered source arrays and local identities for lower.md (standard library)."""
from itertools import product

# Two groups of two taps, each into the same aligned four-entry block.
K, P, R = 11, 2, 4
SIZE = 1 << K
WORDS = list(product(range(R), repeat=4))
ALL = (1 << len(WORDS)) - 1
CHOICE = [[sum((w[i] == j) << a for a, w in enumerate(WORDS))
           for j in range(R)] for i in range(4)]


def template(h, mode, selectors, reverse):
    """Small padded layout. Integer table bit 2*x+y is the value on (x,y)."""
    gates = [None]*3

    def put(x, y, t):
        assert 0 <= x < len(gates) and 0 <= y < len(gates) and 0 <= t < 16
        gates.append((x, y, t))
        return len(gates)-1

    z = put(0, 0, 0)
    xor = lambda a, b: put(a, b, 6)
    land = lambda a, b: put(a, b, 8)
    union = lambda a, b: put(a, b, 14)
    neg = lambda a: put(a, z, 3)

    def control(bit):
        # Toggle just the last of the independent zero-row entries.
        a = z
        for j in range(8*K):
            a = xor(a, put(z, z, bit if j == 8*K-1 else 0))
        return a

    mu = control(mode)
    not_ctx = neg(1)

    def decode(first, second):
        partial = [neg(z)]
        for j in reversed(range(P)):
            a, b = control((first >> j) & 1), control((second >> j) & 1)
            q = union(land(not_ctx, a), land(1, b))
            nq = neg(q)
            partial = [land(x, y) for x in partial for y in (nq, q)]
        return partial

    hit = decode(*selectors[:2])
    group = decode(*selectors[2:])
    left = [put(mu, z, (h >> j) & 1) for j in range(R)]
    right = [land(mu, a) for a in hit]
    base = (len(gates)+R-1) // R * R
    while len(gates) < base:
        put(z, z, 0)
    for x, y in zip(left, right):
        union(x, y)
    taps, results = [], []
    for g in range(2):
        acc = z
        for _ in range(2):
            taps.append(len(gates))
            acc = xor(acc, base) if reverse else xor(base, acc)
        results.append(acc)
    ans = z
    for v, bit in zip(results, group):
        ans = xor(ans, land(v, union(neg(mu), bit)))
    ans = land(ans, union(mu, not_ctx))
    zero = land(land(neg(0), not_ctx), neg(2))
    middle = land(neg(0), 1)
    end = land(not_ctx, 2)
    out = [land(middle, xor(2, ans)), zero, union(land(zero, ans), middle),
           z, end, land(end, ans)]
    while len(gates) < SIZE - 6:
        put(z, z, 0)
    for a in out:
        put(a, z, 12)
    assert len(gates) == SIZE
    assert base % R == 0 and base+R <= taps[0]
    return gates, dict(zip(taps, range(4)))


def check_program(h, mode, selectors, reverse):
    # Evaluate all 256 address assignments in parallel. All eight labels
    # use exactly the same gate records.
    gates, taps = template(h, mode, selectors, reverse)
    alpha, beta, g, f = selectors
    b = sum((sum((w[i] == alpha) if mode else ((h >> w[i]) & 1)
                 for i in (range(2*g, 2*g+2) if mode else range(4))) % 2) << a
            for a, w in enumerate(WORDS))
    c = sum((sum(w[i] == beta for i in range(2*f, 2*f+2)) % 2) << a
            for a, w in enumerate(WORDS)) if mode else 0
    for x in range(8):
        reg = [ALL if x & (1 << j) else 0 for j in (2, 1, 0)]
        for i in range(3, SIZE):
            l, r, t = gates[i]
            u, v = reg[l], reg[r]
            if i in taps:
                root = r if reverse else l
                assert t == 6 and root & (R-1) == 0
                # Substitute each p-bit suffix in the chosen name only.
                selected = sum(reg[root+j] & mask for j, mask in enumerate(CHOICE[taps[i]]))
                if reverse:
                    v = selected
                else:
                    u = selected
            if t == 0:
                y = 0
            elif t == 1:
                y = ALL ^ (u | v)
            elif t == 3:
                y = ALL ^ u
            elif t == 6:
                y = u ^ v
            elif t == 8:
                y = u & v
            elif t == 12:
                y = u
            else:
                assert t == 14
                y = u | v
            reg.append(y)
        expected = [0]*6
        if x == 0:
            expected[1:3] = [ALL, b]
        if x in (2, 3):
            expected[0], expected[2] = c ^ (ALL if x == 3 else 0), ALL
        if x in (1, 5):
            expected[4:] = [ALL, b]
        assert reg[-6:] == expected
    return b, c


def cycle(f):
    return sum(f(i, (i+1) % 3) - f((i+1) % 3, i) for i in range(3))


def local_checks():
    # One varying name per record cannot invalidate the stronger
    # same-record cancellation checked here.
    for u in product((0, 1), repeat=3):
        for h in product((0, 1), repeat=4):
            assert cycle(lambda i, j: h[2*u[i]+u[j]]) == 0
    # The three positions encode different subwords for each tap.
    a, b = (1, 0, 3), (2, 0, 3)
    assert cycle(lambda i, j: (a[i] == a[0]) ^ (b[j] == b[1])) == -2
    # Exact rank of the 2 by 2 sign flattening for every possible table.
    nonsingular = sum(a*d != b*c for a, b, c, d in product((-1, 1), repeat=4))
    assert nonsingular == 8
    print("128 Boolean triangle tests, selector cycle -2, 8/16 full-rank tables")


if __name__ == "__main__":
    local_checks()
    for reverse in (False, True):
        for h in range(16):
            check_program(h, 0, (0, 0, 0, 0), reverse)
        for args in product(range(4), range(4), range(2), range(2)):
            b, c = check_program(0, 1, args, reverse)
            if args == (0, 0, 0, 0):
                # One low address bit changes both responses on the detached path.
                i, j = WORDS.index((0, 1, 0, 0)), WORDS.index((1, 1, 0, 0))
                assert (b >> i) & 1 == (c >> i) & 1 == 1
                assert (b >> j) & 1 == (c >> j) & 1 == 0
        print("tap in name", 2 if reverse else 1, "20480 arrays x 8 labels")
