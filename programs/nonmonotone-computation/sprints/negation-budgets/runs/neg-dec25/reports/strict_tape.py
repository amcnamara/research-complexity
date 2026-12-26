"""Finite controls for the zero- and one-NOT strict success comparisons."""

from itertools import product


def words(k):
    return list(product((0, 1), repeat=k))


def tables(k):
    domain = words(k)
    for vals in words(len(domain)):
        yield dict(zip(domain, vals))


def increasing(f):
    return all(not f[x] or f[y] for x in f for y in f if all(a <= b for a, b in zip(x, y)))


def clauses(d):
    """Build the data words decoded at each coin word, using positive tests."""
    h = d + 4
    k = h // 2
    exception = (1,) * k + (0,) * k
    lookup = {}
    for c in words(h):
        # The high and low clips have priority. Only the k-layer needs both signs.
        neg = tuple(int(sum(c) - bit >= k) for bit in c)
        if sum(c) == k:
            assert all(u + v == 1 for u, v in zip(c, neg))
        special = c[0] and any(c[i] for i in range(k, h))
        assert sum(c) != k or bool(special) == bool(c[0] and c != exception)
        default = int(sum(c) > k or (sum(c) == k and special))
        guesses = []
        if sum(c) == k and neg[0]:
            for j in range(d + 1):
                guesses.append(neg[1:1+j] + c[1+j:1+d])
        lookup[c] = (default, guesses)
    H = 1 << h
    assert sum(s for s, _ in lookup.values()) == H // 2 - 1
    for y in words(d):
        assert sum(y in guesses for _, guesses in lookup.values()) >= 3
    return lookup


def shared_accept(f, x, y):
    y = y[:len(x)]
    return f[y] and all(a <= b for a, b in zip(y, x))


def zero():
    # OR of two increasing functions on one common tape. Dualizing covers AND.
    count = 0
    for n, m in ((1, 1), (2, 1), (2, 2), (3, 1)):
        d = max(n, m) + max(n, m) % 2
        data = clauses(d)
        Fs = [f for f in tables(n) if increasing(f)]
        Gs = [g for g in tables(m) if increasing(g)]
        for f, g in product(Fs, Gs):
            for x, z in product(f, g):
                expect = f[x] or g[z]
                votes = sum(base or any(shared_accept(f, x, y) or shared_accept(g, z, y)
                                        for y in guesses)
                            for base, guesses in data.values())
                assert (2 * votes - len(data)) * (2 * expect - 1) >= 2
                count += 1
    return count


def one():
    count = 0
    for n in range(1, 4):
        H = 1 << (2 * n - 1).bit_length()
        e = H // 2 - 1
        for f in tables(n):
            for x in f:
                v = sum(x)
                for a in range(n + 1):
                    neg = tuple(int(v - bit >= a) for bit in x)
                    if v == a:
                        assert all(u + z == 1 for u, z in zip(x, neg))
                    # Dual-rail DNF, then clip the output to its intended layer.
                    raw = any(f[y] and all((x[i] if bit else neg[i])
                                           for i, bit in enumerate(y)) for y in f)
                    assert (v > a or (v >= a and raw)) == (v + f[x] >= a + 1)
                votes = 0
                for Z in range(H):
                    flag = int(2 * v + Z >= H)
                    lo = 2 * (v + f[x]) + Z >= H - e
                    hi = 2 * (v + f[x]) + Z >= 2 * H - e
                    y = hi or (lo and not flag)
                    assert y == ((2 * v + Z) % H + 2 * f[x] >= H - e)
                    votes += int(y)
                assert (2 * votes - H) * (2 * f[x] - 1) == 2
                count += 1
    return count


if __name__ == "__main__":
    print("shared tape, two increasing factors", zero())
    print("one NOT, arbitrary Boolean tables", one())
