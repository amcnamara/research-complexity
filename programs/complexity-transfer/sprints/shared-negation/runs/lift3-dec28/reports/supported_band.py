"""Finite controls for the two switch modes and the one-copy padding formula."""
from itertools import combinations, product

V = range(6)
p, q = 0, 3
edges = [(u, (u + 1) % 6) for u in V] + [(1, 4), (2, 5)]
E = range(len(edges))
stars = [tuple(i for i, e in enumerate(edges) if u in e) for u in V]
domains = [s for size in range(4) for s in combinations(E, size)]


def giant(domain, odd):
    unseen = set(V) - ({q} if odd else set())
    parts = []
    while unseen:
        part = {unseen.pop()}
        while True:
            extra = {v for i, e in enumerate(edges) if i not in domain
                     and part.intersection(e) for v in e if v in unseen}
            if not extra:
                break
            part.update(extra)
            unseen.difference_update(extra)
        parts.append(part)
    # The finite instance may have ties. Use the full union over eligible
    # defect locations and test the family properties directly.
    return set().union(*(s for s in parts if len(s) == max(map(len, parts))))


def check(x, y):
    def allowed(u, word):
        return sum(word) % 2 == (y if u == p else 0) or (
            u == q and x and word == (0, 1))

    def restrict(row, indices):
        return tuple(row[i] for i in indices)

    family = {s: set() for s in domains}
    possible = False
    modes = range(x + 1)
    parts = {(s, m): giant(s, m) for s in domains for m in modes}
    for row in product(range(2), repeat=len(edges)):
        local = [restrict(row, stars[u]) for u in V]
        fail = {u for u in V if not allowed(u, local[u])}
        possible |= not fail
        for m in modes:
            if m and local[q] != (0, 1):
                continue
            defect = {u for u in V if sum(local[u]) % 2 !=
                      (y if u == p else m if u == q else 0)}
            if len(defect) != (y ^ m):
                continue
            for s in domains:
                if defect <= parts[s, m]:
                    family[s].add(restrict(row, s))
    assert possible == (not y or bool(x))
    for s, words in family.items():
        assert words
        for j in range(len(s)):
            assert {z[:j] + z[j+1:] for z in words} == family[s[:j] + s[j+1:]]
    for u, s in enumerate(stars):
        assert family[s] == {z for z in product(range(2), repeat=len(s))
                             if allowed(u, z)}


def price():
    count = 0
    for p0 in (16, 32, 48, 64, 80):
        v = p0 // 16
        for w in range(1, p0 + 1):
            ranks = (p0 - v + w) // w
            bits = (ranks - 1).bit_length()
            k = 1 << bits
            d, base = 8 * p0, 1000
            for a in (base + v + w * (k - 1), base + v + d):
                ones = a - base - v - w * (k - 1)
                assert 0 <= ones and ones + w * (k - 1) <= d
                for weight in range(v, p0 + 1):
                    r = (weight - v) // w
                    pad = ones + sum(w << i for i in range(bits) if not (r >> i) & 1)
                    assert base + weight + pad == a + (weight - v) % w
                    count += 1
    return count


if __name__ == "__main__":
    for x, y in product(range(2), repeat=2):
        check(x, y)
    print("4 switch cases,", len(domains), "domains each,", price(), "padding cases")
