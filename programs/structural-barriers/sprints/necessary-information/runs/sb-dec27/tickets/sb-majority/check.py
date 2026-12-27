"""Finite checks of majority.md. Run with Python 3, assertions enabled.

All tables, pairs and transcripts of three example protocols at seven bits.
Coordinates use zero-based indexing. Neither the table nor the probe trace is
passed to the decoder. A read appended after termination has no protocol cost.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import comb, isqrt

N = 3
H = 2**N - 1
K = H // 2
PAIRS = tuple(product(range(H), repeat=2))
TABLES = tuple(product(range(2), repeat=H))
MIDDLE = {v for v in TABLES if sum(v) in (K, K + 1)}


def bits(x, width):
    assert 0 <= x < 2**width
    return format(x, f"0{width}b")


class Play:
    def __init__(self, table):
        self._v = table
        self.seen = {}
        self.path = []
        self.late = False

    def probe(self, j):
        self.seen[j] = self._v[j]
        return self.seen[j]

    def step(self, seed):
        # The next location depends on the reader prefix and earlier values.
        free = [j for j in range(H) if j not in self.seen]
        j = (seed + len(self.seen) + 3 * sum(self.seen.values())) % len(free)
        return self.probe(free[j])

    def send(self, speaker, word):
        self.path.extend((speaker, int(x)) for x in word)
        if speaker == "R" and len(self.seen) == H:
            self.late = True

    def block(self, indices, width):
        word = "".join(str(self.probe(i)) for i in indices)
        self.send("O", word.ljust(width, "0"))

    def order(self):
        return tuple(self.seen) + tuple(j for j in range(H) if j not in self.seen)


def blocks(p, z):
    # g = 2. Use a two-bit joint hint, then a majority bit and four slots.
    row = (z[0] // 4, z[1] // 4)
    p.send("R", bits(row[0] * 2 + row[1], 2))
    for _ in range(H):
        p.step(row[0] * 2 + row[1])
    c = int(sum(p.seen.values()) > K)
    p.send("O", str(c))
    start = 4 * row[c]
    p.block(range(start, min(start + 4, H)), 4)


def adaptive(p, z):
    # First disclose one bit of the first address. Stop at a certificate
    # if possible. At most two reader bits are left after this prefix.
    prefix = z[0] // 4
    p.send("R", str(prefix))
    counts = [0, 0]
    while len(p.seen) < H - 1 and max(counts) <= K:
        counts[p.step(prefix)] += 1
    if max(counts) > K:
        c = counts.index(K + 1)
        p.send("O", "1" + str(c))
        b = z[c] // 2
        p.send("R", bits(b, 2))
        p.block(range(2*b, min(2*b + 2, H)), 2)
        return

    p.send("O", "0")
    u, w = (z[0] // 2) % 2, z[1] // 4
    p.send("R", str(u) + str(w))
    start = (4 * prefix + 2 * u, 4 * w)
    sides = [range(s, min(H, s + width)) for s, width in zip(start, (2, 4))]
    union = set(sides[0]) | set(sides[1])
    if union <= p.seen.keys() and len({p.seen[j] for j in union}) == 1:
        # Same bit for every possible answer. The last probe is never made.
        p.send("O", "1" + str(p.seen[start[0]]))
        return

    c = p.step(prefix)  # after an exact tie, the last bit decides
    p.send("O", "0" + str(c))
    p.block(sides[c], (2, 4)[c])


def unrestricted(p, z):
    # Deliberately outside the deadline. The selected projection is tiny.
    for _ in range(H):
        p.step(0)
    c = int(sum(p.seen.values()) > K)
    p.send("O", str(c))
    p.send("R", bits(z[c], N))
    p.send("O", str(p.probe(z[c])))


def decode(model, z, observer):
    if model is unrestricted:
        return observer[1]
    if model is blocks:
        return observer[1 + z[observer[0]] % 4]
    if observer[0]:
        return observer[2 + z[observer[1]] % 2]
    if observer[1]:
        return observer[2]
    c = observer[2]
    return observer[3 + z[c] % (2, 4)[c]]


def audit(model):
    # Check public speaker decisions, private reader strategies, and full
    # transcript rectangles independently of the protocol's branch labels.
    speakers, decisions, observer_moves = {}, {}, {}
    by_table, by_pair = defaultdict(set), defaultdict(set)
    tables, pairs, plays = defaultdict(set), defaultdict(set), {}
    q = 0
    for v, z in product(TABLES, PAIRS):
        p = Play(v)
        model(p, z)
        path = tuple(p.path)
        for j, (speaker, bit) in enumerate(path + (("end", None),)):
            t = path[:j]
            assert speakers.setdefault(t, speaker) == speaker
            if speaker == "R":
                assert decisions.setdefault((z, t), bit) == bit
            if speaker == "O":
                assert observer_moves.setdefault((v, t), bit) == bit
        word = [b for speaker, b in path if speaker == "O"]
        assert len(path) - len(word) <= N
        assert p.late == (model is unrestricted)
        q = max(q, len(word))
        assert decode(model, z, word) == v[z[int(sum(v) > K)]]
        by_table[v].add(path)
        by_pair[z].add(path)
        tables[path].add(v)
        pairs[path].add(z)
        plays[v, z] = (path, p.order(), len(p.seen))
    assert all(len(t) <= 2**N for t in by_table.values())
    assert all(len(t) <= 2**q for t in by_pair.values())
    side, a = {}, {}
    for path, y in pairs.items():
        assert all(plays[v, z][0] == path for v, z in product(tables[path], y))
        projection = [{z[c] for z in y} for c in range(2)]
        m0, m1 = map(len, projection)
        d = int(m1 > m0)
        side[path] = d
        a[path] = min(K, max(m0, m1))
        for i in projection[d]:
            assert len({v[i] for v in tables[path] if int(sum(v) > K) == d}) <= 1

    tied, good, switched, skipped, changed = 0, 0, 0, 0, 0
    inv_t, inv_g, moment = Fraction(), Fraction(), 0
    for z in PAIRS:
        strings, mass = set(), Counter()
        local = 0
        for v in MIDDLE:
            path, order, actual = plays[v, z]
            string = tuple(v[i] for i in order)
            assert string not in strings
            strings.add(string)
            if sum(string[:-1]) != K:
                continue
            local += 1
            tied += 1
            skipped += actual < H
            u = list(v)
            u[order[-1]] ^= 1
            alt, other, _ = plays[tuple(u), z]
            assert order == other and tuple(u) in MIDDLE
            changed += alt != path
            switched += pairs[alt] != pairs[path]
            inv_t += Fraction(1, len(pairs[path]))
            if string[-1] == side[path]:
                good += 1
                inv_g += Fraction(1, len(pairs[path]))
                mass[path] += 2**a[path]
        assert strings == MIDDLE and local == 2 * comb(H - 1, K)
        assert all(x <= len(MIDDLE) for x in mass.values())
        moment += sum(mass.values())
    if model is unrestricted:
        assert q == 2 and switched == tied and good == 0
    else:
        assert switched == 0 and 2 * good == tied and 2 * inv_g == inv_t
        assert H * inv_g <= 2 * good and moment < good * 2**(q + 2)
        if model is adaptive:
            assert 0 < skipped < tied and 0 < changed < tied
    print(f"{model.__name__}: q={q}, ties={tied}, larger side={good}, "
          f"unread on tie={skipped}, transcript changes={changed}, "
          f"reader set changes={switched}")


def numbers():
    for n in range(3, 12):
        h = 2**n - 1
        k, g = h // 2, isqrt(h + 1)
        size = 2 * comb(h, k)
        assert 4*h*comb(h - 1, k) == (h + 1)*size
        assert 8*k*k >= 9*h
        assert g*g <= 2**n and (h + g - 1)//g <= g + 2
        for a in range(k + 1):
            assert (comb(h - a, (h - a)//2) << a) <= size
    print("Layer counts, clipping and encoding bounds passed for n = 3 through 11.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    for protocol in (blocks, adaptive, unrestricted):
        audit(protocol)
    numbers()
