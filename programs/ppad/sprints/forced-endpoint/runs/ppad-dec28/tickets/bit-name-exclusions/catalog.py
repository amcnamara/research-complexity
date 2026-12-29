"""Small binary-field tests of the catalog, sharing and layered closures."""
from collections import Counter
from itertools import permutations
from random import Random


def rem(a, p):
    while a.bit_length() >= p.bit_length():
        a ^= p << (a.bit_length() - p.bit_length())
    return a


def modulus(degree):
    return next(f for f in range(1 << degree, 2 << degree)
                if all(rem(f, q) for q in range(2, 2 << (degree//2))))


def mul(a, b, f):
    s = 0
    while b:
        if b & 1:
            s ^= a
        b >>= 1
        a <<= 1
    return rem(s, f)


def alphabet(n, ell, h):
    f = modulus(h)
    values = set()
    for v in range(1 << h):
        for x in range(1 << h):
            y, a, bits = v, 0, 0
            while bits < ell:
                a = (a << h) | y
                bits += h
                y = mul(x, y, f)
            values.add(a >> (bits-ell))
    return [sorted(a ^ (n+j) for a in values) for j in (1, 2, 3)]


def build(rng, legal, m, z, r):
    ell, h = m.bit_length()-1, z.bit_length()-1
    poly = modulus(ell)
    for trial in range(1, 1001):
        usable = []
        for _ in range(r):
            a, b = rng.randrange(m), rng.randrange(m)
            entry = {mul(a, v << (ell-h), poly) ^ b for v in range(z)}
            if a and entry <= legal:
                usable.append(entry)
        if 10*len(usable) < 9*r:
            continue
        degrees = [sum(not a.isdisjoint(b) for b in usable)-1 for a in usable]
        if max(degrees)*10 > r or max(degrees) == 0:
            continue
        linear = [[x ^ min(a) for x in a] for a in usable]
        losses = [sum(all((x & mask).bit_count() % 2 == 0 for x in row)
                      for row in linear) for mask in range(1, m)]
        if max(losses)*z <= 3*r:
            return usable, trial, max(degrees), max(losses)
    raise AssertionError("no toy catalog")


def toy():
    # Toy parameters for the algebraic checks, not the asymptotic exponents.
    n, ell, h, r = 64, 12, 2, 32
    m, z = 1 << ell, 1 << h
    rng = Random(1429)
    labels = set(range(n+1, m+1))
    anchors = alphabet(n, ell, h)
    H = {m}.union(*anchors)
    assert H <= labels and len(H) == 3*(1+z*(z-1))+1
    entries, attempt, degree, loss = build(rng, labels-H, m, z, r)
    layer = set().union(*entries)
    assert not layer & H and len(layer) < len(entries)*z
    triples = []
    for p in permutations(range(len(entries)), 3):
        a, b, c = [entries[i] for i in p]
        if a.isdisjoint(b) and a.isdisjoint(c) and b.isdisjoint(c):
            triples.append(p)
    assert r**3/5 <= len(triples) <= r**3
    for j in range(3):
        counts = Counter(p[j] for p in triples)
        assert len(counts) == len(entries) and min(counts.values()) >= r*r/4
    print("toy catalog, attempt, entries, max overlap, max loss, triples, H, D",
          attempt, len(entries), degree, loss, len(triples), len(H), len(layer))

    reads = {}
    for c in labels:
        reads[c] = set()
        for _ in range(2):
            groups = (anchors if c in H | layer else
                      [sorted(entries[j]) for j in rng.choice(triples)])
            triple = [rng.choice(g) for g in groups]
            assert len(set(triple)) == 3 and m not in triple
            reads[c].update(triple)
        assert reads[c] <= (H if c in H | layer else layer)
    assert all(reads[j] <= H for row in reads.values() for j in row)
    for _ in range(512):
        seed = set(rng.sample(sorted(labels), rng.randint(1, 64)))
        closed = H.union(seed, *(reads[c] for c in seed))
        assert len(closed) <= len(H)+7*len(seed)
        assert all(reads[c] <= closed for c in closed)
    print("closed sets, ordered name fields", 512, 6*len(reads))


def coverage():
    # Condition a single translated subspace on containing each legal label.
    # Verify the loss bound against exact enumeration, including rejections.
    ell, h = 8, 2
    m, z = 1 << ell, 1 << h
    poly = modulus(ell)
    bad = set(range(19)) | {32, 64, 128}
    total = Counter()
    survivors = Counter()
    for a in range(1, m):
        linear = [mul(a, v << (ell-h), poly) for v in range(z)]
        for b in range(m):
            entry = {x ^ b for x in linear}
            total.update(entry)
            if entry.isdisjoint(bad):
                survivors.update(entry)
    assert len(survivors) == m-len(bad)
    for y in range(m):
        assert total[y] == (m-1)*z
        if y not in bad:
            assert (total[y]-survivors[y])*(m-1) <= total[y]*(z-1)*len(bad)
    print("translated entries, legal target labels, min surviving multiplicity",
          m*(m-1), len(survivors), min(survivors.values()))


if __name__ == "__main__":
    toy()
    coverage()
