"""Controls for independent replies on mixed triples."""
from itertools import combinations, product


def arity_one(m, triple):
    # Pick a nonzero destination c with a set bit absent in a.
    a, b, c = sorted(triple)
    i = b & -b
    j = (c & ~a) & -(c & ~a)
    assert 0 < i < (1 << m) and 0 < j < (1 << m)
    s = [c if u & i else a for u in range(1 << m)]
    p = [b if u & j else 0 for u in range(1 << m)]
    assert p[0] == p[s[0]] == 0 and s[0] != 0
    edges = {(u, v) for u, v in enumerate(s) if p[v] == u}
    assert edges == {(0, a), (b, c)}
    answers = {u for u in range(1, 1 << m)
               if (p[s[u]] == u) != (s[p[u]] == u)}
    assert answers == set(triple)


def controls():
    n = 0
    for m in (3, 4, 5):
        for triple in combinations(range(1, 1 << m), 3):
            arity_one(m, triple)
            n += 1
    triple = (1, 2, 4)
    assert all(sum((x >> i) & 1 for x in triple) == 1 for i in range(3))
    # A single transcript can be simultaneously valid for every triple
    # in five points. A list of two cannot hit them all.
    five = (1, 2, 3, 4, 8)
    triples = list(combinations(five, 3))
    for labels in product((0, 1), repeat=5):
        reply = int(sum(labels) >= 3)
        label = dict(zip(five, labels))
        for t in triples:
            assert reply in {label[x] for x in t}
    for pair in combinations(five, 2):
        assert any(set(pair).isdisjoint(t) for t in triples)
    assert all(set(t) & set(u) for t in triples for u in triples)
    print(n, "arity-one triples, 32 common reply tests on 10 triples")


def binary_field(n, k):
    assert 0 <= n < 1 << k
    return format(n, "0%db" % k)


def parsed(m, k, record):
    rw = k.bit_length()
    nw = m.bit_length()
    assert len(record) == rw + k*nw + 2**k
    a = int(record[:rw], 2)
    assert a <= k
    names = [int(record[j:j+nw], 2) for j in range(rw, rw+k*nw, nw)]
    assert all(1 <= j <= m for j in names[:a])
    assert not any(names[a:])
    table = record[rw+k*nw:]
    assert "1" not in table[2**a:]
    return a, tuple(names[:a]), table[:2**a]


def projection(m, k):
    # Make a new record using only the old fields and fixed zeros.
    # Test every arity, including equal live names if allowed.
    tested = repeats = 0
    n = m.bit_length()
    for a in range(3):
        for names in product(range(1, m+1), repeat=a):
            for bits in product("01", repeat=1 << a):
                old = (binary_field(a, 2)
                       + "".join(binary_field(j, n) for j in names)
                       + "0" * (n*(2-a))
                       + "".join(bits) + "0"*(4-(1 << a)))
                new = ("0"*(k.bit_length()-2) + old[:2+2*n]
                       + "0"*((k-2)*n) + old[-4:] + "0"*((1 << k)-4))
                assert parsed(m, 2, old) == parsed(m, k, new)
                tested += 1
                repeats += len(set(names)) != a
    return tested, repeats


def record_controls():
    counts = [projection(m, k) for m in (3, 4, 7, 8, 15, 16) for k in range(2, 9)]
    print(sum(a for a, _ in counts), "record extensions,",
          sum(b for _, b in counts), "with repeated live names")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use assertions")
    controls()
    record_controls()
