"""Two legal NOT orders of one selector, including the two clamp failures."""
from itertools import combinations


def bits(a, n):
    assert 0 <= a < (1 << n)
    return tuple(map(int, format(a, f"0{n}b")))


def evaluate(k, g, P, x, markers, clamp=None):
    # Toy control tasks have one marker each, already evaluated.
    t = (k-1)//2
    v, T = 2*g, 1 << (k-1-t)
    u = x//(v*T)
    r = (markers & u).bit_count()
    H = int(r != 0)
    adjusted = max(x-1, x-r)
    assert adjusted == x-H
    # True suffix reached by positive thresholds [adjusted >= v*(u*T+s)].
    suffix = 0
    for power in reversed(range(k-1-t)):
        bound = suffix+(1 << power)
        if adjusted >= v*(u*T+bound):
            suffix = bound
    q = u*T+suffix
    assert q == max(u*T, (x-H)//v)
    pad = P-v*q
    out = 1-H if clamp is None else clamp
    if suffix:
        pad = max(0, pad+2*out-1)
    assert 0 <= pad <= P
    if clamp is None:
        assert P <= x+pad < P+v+1
    normal = bits(q, k-1)
    return (normal+(H,), normal[:t]+(H,)+normal[t:], x+pad)


def credited(x, y):
    gains = []
    for i, (a, b) in enumerate(zip(x, y)):
        if a < b:
            gains.append(i)
        elif a > b and len(gains) == 1:
            yield gains[0], i


def boundaries():
    states = steps = clamps = 0
    for k in range(5, 10):
        t = (k-1)//2
        T = 1 << (k-1-t)
        for g in (1, 2, 4):
            v = 2*g
            for P in [g*(1 << (k-1)), g*((1 << k)-1), g*(1 << k)-1]:
                for x in range(P+1):
                    for mask in range(1 << t):
                        # t single-bit markers for the monotone transition test.
                        used = mask.bit_count()
                        if not used <= x <= P-t+used:
                            continue
                        p, s, _ = evaluate(k, g, P, x, mask)
                        states += 1
                        for a in {mask} | {mask | (1 << r) for r in range(t)}:
                            if x == P or not a.bit_count() <= x+1 <= P-t+a.bit_count():
                                continue
                            p2, s2, _ = evaluate(k, g, P, x+1, a)
                            assert p <= p2 and s <= s2
                            steps += 1
                for q in range(T+1, P//v):
                    if q % T == 0 or q % T == T-1:
                        continue
                    assert evaluate(k, g, P, v*q, 0, 0)[2] == P-1
                    assert evaluate(k, g, P, v*(q+1), (1 << t)-1, 1)[2] == P+v+1
                    clamps += 1
    return states, steps, clamps


def restoration():
    comparisons = lost = 0
    for k in range(5, 11):
        g, P = 2, 2*((1 << k)-1)
        t = (k-1)//2
        T = 1 << (k-1-t)
        qtop = ((1 << t)-1)*T + T//2
        for i in range(t):
            controls = [t-1-i]+[r for r in range(t) if r != t-1-i]
            chain = []
            for q in range(1, qtop+1):
                n = 0 if q == 1 else max(1, t-(qtop-q))
                mask = sum(1 << r for r in controls[:n])
                chain.append(evaluate(k, g, P, 2*g*q+2, mask))
            late, early = set(), set()
            for (x, a, _), (y, b, _) in combinations(chain, 2):
                assert x < y and a < b
                late.update(credited(x, y))
                early.update(credited(a, b))
                comparisons += 1
            for j in range(t, k-1):
                assert (i, j) in late
                assert (i, j+1) not in early
                lost += 1
    return comparisons, lost


def holes():
    tested = 0
    cube = [bits(i, 4) for i in range(16)]
    for i, j in combinations(range(4), 2):
        pairs = []
        for u in range(16):
            if not cube[u][i] and cube[u][j]:
                v = u ^ (8 >> i) ^ (8 >> j)
                assert (i, j) in set(credited(cube[u], cube[v]))
                pairs.append((1 << u) | (1 << v))
        for subset in range(1 << 16):
            have = sum(subset & pair == pair for pair in pairs)
            assert have >= subset.bit_count()-12
            tested += 1
        # Remove exactly the quarter with (0,1).
        left = [x for x in cube if x[i] or not x[j]]
        assert len(left) == 12
        assert all((i, j) not in set(credited(x, y)) for x, y in combinations(left, 2))
    return tested


if __name__ == "__main__":
    print("states, steps, clamp pairs", boundaries())
    print("comparisons, lost physical pairs", restoration())
    print("coarse families with designated pair", holes())
