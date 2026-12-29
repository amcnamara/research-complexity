"""Four internal cycle edges and one exterior bit per site, across all direction tuples."""
from functools import lru_cache
from itertools import product


def logsize(n):
    assert n.bit_count() == 1
    return n.bit_length()-1


def bit(word, i):
    return word >> (i % 4) & 1


def local(i, wire, out):
    return bit(wire, i-1) + 2*bit(wire, i) + 4*bit(out, i)


def directions():
    return tuple(frozenset(y for y in range(8) if m >> y & 1)
                 for m in range(1, 256, 2)
                 if all(m >> (a ^ b) & 1 for a, b in product(range(8), repeat=2)
                        if (m >> a & m >> b) & 1))


@lru_cache(None)
def two(a, b):
    # Join the adjacent right and left bit. Keep outer bits and one exponent.
    ans = {(x & 1) | (y & 2) for x in a for y in b if x >> 1 == y & 1}
    mult = sum((j << 1) in a and j in b for j in range(2))
    assert all(sum((u+2*j) in a and (j+2*v) in b for j in range(2)) == mult
               for u, v in ((p & 1, p >> 1) for p in ans))
    return ans, logsize(mult)


def cycle(lists):
    a, x = two(*lists[:2])
    b, y = two(*lists[2:])
    return logsize(sum(2*(p & 1)+(p >> 1) in b for p in a)) + x + y


def run():
    spaces = directions()
    assert len(spaces) == 16
    dual = {u: frozenset(i for i in range(4)
                         if all((i & x).bit_count() % 2 == 0 for x in u))
            for u in spaces}
    reduced = {u: u & frozenset(range(4)) for u in spaces}
    # Each mask below is a bit table of all pairs (internal,external).
    allowed = {(i, a): sum(1 << (16*out+wire)
                          for out, wire in product(range(16), repeat=2)
                          if local(i, wire, out) in a)
               for i in range(4) for a in spaces}
    checked = both = quotient = 0
    for ds in product(spaces, repeat=4):
        inside = cycle([reduced[u] for u in ds])
        orth = cycle([dual[u] for u in ds])
        full = (1 << 256)-1
        for i, u in enumerate(ds):
            full &= allowed[i, u]
        counts = [((full >> (16*j)) & 65535).bit_count() for j in range(16)]
        d = logsize(sum(z > 0 for z in counts))
        assert set(counts) <= {0, 1 << inside}
        total = sum(logsize(len(u)) for u in ds)
        assert d == total-4+orth-inside
        # Keep only the sum of the four exterior bits as the reading.
        parity = {j.bit_count() & 1 for j in range(16) if counts[j]}
        invisible = logsize(sum(counts[j] for j in range(16) if j.bit_count() % 2 == 0))
        assert logsize(len(parity)) == total-4+orth-invisible
        checked += 1
        both += inside > 0 and orth > 0
        quotient += d > logsize(len(parity))
    print("direction tuples", checked, "both corrections nonzero", both, "rank savings", quotient)
    assert both > 0 and quotient > 0


if __name__ == "__main__":
    run()
