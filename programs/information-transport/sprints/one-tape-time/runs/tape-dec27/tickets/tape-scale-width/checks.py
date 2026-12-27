"""Finite structural checks for width.md, polarity.md and cuts.md. No dependencies."""

from itertools import product


def bits(length):
    return product((0, 1), repeat=length)


def ceil_log(x):
    assert x > 0
    return (x - 1).bit_length()


def parameters():
    """Use known cube roots on both sides of boundaries. Never construct 2**n."""
    rows = 0
    for s in (17, 20, 23):
        ell = s**3
        n = 1 << ell
        assert (ell - 8) % 3 == 0
        top = 1 << ((ell - 8) // 3)
        for S, k in (
            (256 * n * ell, s),
            (256 * n * (s + 1) ** 3 - 1, s),
            (256 * n * (s + 1) ** 3, s + 1),
            (n * n - 1, top - 1),
            (n * n, top),
        ):
            assert 256 * n * k**3 <= S < 256 * n * (k + 1) ** 3
            f = ceil_log((n * k + ell - 1) // ell)
            j = ceil_log(k * ell)
            a, q = 1 << f, 1 << j
            t = a * q
            assert f + j + f + 1 < n and j <= f <= 2 * ell
            assert n * k**2 <= t < 4 * n * k**2
            assert n * k <= 2 * f * a and f * k <= 2 * j * q
            w = (ell + 1) // 2
            batches = (q + w - 1) // w
            assert batches <= 6 * k
            horner = 14 * (f**2 * ((n - f - j - 1) // f) + j**2 * ((f - 1) // j))
            assert horner <= 28 * n * ell + 56 * ell**2
            trees = 4 * (t + q) + 4 * ell + 2
            assert horner + trees + batches * ((1 << w) + t) + 2 * t <= S
            K = k // 8
            h = K * t // 2
            assert K * t * k - K * (K - 1) * 2 * t >= h * k
            assert h * 65536 >= S
            # Illustrative F and g, not a bound on all fixed machine constants.
            F, g = 32 * n, 3
            W = h // (32 * g)
            assert 2 * (F + 2 * g * W + h // 8) <= h and K * F <= h
            rows += 1
    return rows


def reply(word):
    if not word:
        return 0
    assert len(word) == 6
    return word[2 * word[4] + word[5]]


def mixed_visits():
    """One live word spans six emitting visits plus a silent one.
    Inside one visit submissions vary in number. The last word is abandoned.
    """
    trials = 0
    for address, r in product(range(4), range(2)):
        suffix = (address // 2, address % 2)
        words = [w + suffix for w in bits(4) if w[address] == r]
        # Same accepting path index at each interruption, including after bit 6.
        for w in words:
            assert reply(w) == r
        for left, right, other in product(words, repeat=3):
            # Pieces from each group are reused nonconsecutively.
            visits = [[("call", 0)] * (1 + left[0])]
            owners = (left, right, other, right, left, other)
            for i, donor in enumerate(owners):
                if i == 0:
                    visits[0].extend([("emit", b) for b in donor] + [("call", r)])
                visits.append([("emit", donor[i])])
                if i == 2:
                    visits.extend([[], [("wait", None)]])
            visits.extend([[], [("call", r), ("call", 0)]])
            visits.extend([[("emit", b) for b in donor] for donor in (left, right)])
            pending = []
            for visit in visits:
                for event, value in visit:
                    if event == "emit":
                        pending.append(value)
                    elif event == "call":
                        assert reply(pending) == value
                        pending = []
                    else:
                        assert event == "wait"
            assert len(pending) == 12
            trials += 1
    return trials


def copies():
    # A toy projection with each coordinate on both sides and in several chunks.
    order = (0, 1, 2, 3, 2, 3, 1, 0, 3, 1, 0, 2)
    support = {tuple(seed[i] for i in order) for seed in bits(4)}

    def disagree(word):
        return any(len({v for j, v in zip(order, word) if j == i}) > 1 for i in range(4))

    assert all(disagree(w) == (w not in support) for w in bits(12))
    for a, b in product(support, repeat=2):
        assert disagree(a[:6] + b[6:]) == (a != b)
    return len(support)


def plane():
    """Check the base incidence, unique winners, and minimum touches at zero."""
    lines = [tuple((i + x) % 7 for x in (0, 1, 3)) for i in range(7)]
    for i, line in enumerate(lines):
        assert sorted(other.index(i) + 1 for other in lines if i in other) == [1, 2, 3]
        assert all(len(set(line) & set(other)) == 1 for other in lines if line != other)
    cost = 21
    successes = 0
    for row in product(range(4), repeat=7):
        wins = sum(tuple(row[p] for p in line) == (1, 2, 3) for line in lines)
        assert wins <= 1
        successes += wins
        # With b zero cells touched at a point the best it can rule out
        # are labels 1 through b, by touching the first b cells in order.
        if all(any(row[p] >= j for j, p in enumerate(line, 1)) for line in lines):
            cost = min(cost, sum(row))
    assert cost == 7 and successes == 7 * 4**4
    return cost, successes


def cut_protocol():
    """Exhaust all cuts in the middle for a small unambiguous certificate family."""
    terms = (((0, 1), (1, 0)), ((1, 1), (2, 0)), ((2, 1), (0, 0)))

    def certificate(w):
        hits = [t for t in terms if all(w[i] == b for i, b in t)]
        assert len(hits) <= 1
        return hits[0] if hits else None

    trials = 0
    for x, y, z in product(bits(3), bits(6), bits(3)):
        a = tuple(y[2 * i + x[i]] for i in range(3))
        b = tuple(y[2 * i + z[i]] for i in range(3))
        target = certificate(a) is not None and certificate(a) == certificate(b)
        if x == z:
            assert target == (certificate(a) is not None)
        for cut in range(7):
            mid = tuple(a[i] if 2 * i < cut else b[i] for i in range(3))
            witness = certificate(mid)
            passed = witness is not None and all(a[i] == b[i] == v for i, v in witness)
            assert passed == target
            trials += 1
    return trials


def scales():
    for r in (1, 2, 5, 18, 512):
        d = ceil_log(3**r + 1) * 21**r
        v = 7**r
        n = (r + 1) ** 4 * 6**r
        index_bits = ceil_log((32 * d**3) ** 2)
        M = 1 << index_bits
        assert v <= d and 2 * (v + 1) < v * index_bits
        assert d * (2 * d * (d + 2) - 1) * 32 <= 6 * (1 << (index_bits // 2))
        assert ceil_log(d * (M + 2 * index_bits)) < n
        if r == 512:
            # A coarse upper bound on t at the smallest S.
            assert 7**r > 1000 * 4 * n * ceil_log(n) ** 2
    return 5


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    print("Source parameter rows", parameters())
    print("Mixed traces", mixed_visits())
    print("Toy support size", copies())
    print("Fano minimum cost and unique successes", plane())
    print("Middle-cut trials", cut_protocol())
    print("Lift parameter rows", scales())
