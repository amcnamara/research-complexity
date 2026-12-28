"""Exact tests of the half-set cover, incident-edge record and separate bit caps."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, permutations
from math import comb, prod


@cache
def pair_count(a):
    assert a >= 0 and a % 2 == 0
    return prod(range(1, a, 2))


def matchings(vertices):
    if not vertices:
        yield ()
        return
    u, *rest = vertices
    for j, v in enumerate(rest):
        for tail in matchings(rest[:j]+rest[j+1:]):
            yield ((u, v),) + tail


def partner_rank(vertices, pairs):
    """Use the remaining partner ranks in the natural vertex order."""
    live = sorted(vertices)
    rank = 0
    for u, v in sorted(pairs):
        assert u == live.pop(0)
        rank = rank*len(live) + live.index(v)
        live.remove(v)
    assert not live
    return rank


def unrank_partners(vertices, rank):
    live = sorted(vertices)
    assert 0 <= rank < pair_count(len(live))
    pairs = []
    while live:
        u = live.pop(0)
        j, rank = divmod(rank, pair_count(len(live)-1))
        pairs.append((u, live.pop(j)))
    return pairs


def record_count(a):
    return pair_count(a) + comb(a, 2)*a*(a-1)*pair_count(a-2)


def encode(n, u, record):
    """A record contains exactly the edges meeting u, each edge sorted."""
    a = n//2
    inner, crossing = [], []
    for i, j in record:
        assert i in u or j in u
        if i in u and j in u:
            inner.append((i, j))
        else:
            crossing.append((i, j) if i in u else (j, i))
    if not crossing:
        return partner_rank(u, inner)
    assert len(crossing) == 2
    first, other = zip(*sorted(crossing))
    h = list(combinations(sorted(u), 2)).index(first)
    o = list(permutations(sorted(set(range(n))-u), 2)).index(other)
    rank = partner_rank(u-set(first), inner)
    return pair_count(a)+(h*a*(a-1)+o)*pair_count(a-2)+rank


def decode(n, u, rank):
    a = n//2
    assert len(u) == a and 0 <= rank < record_count(a)
    if rank < pair_count(a):
        return tuple(unrank_partners(u, rank))
    code, sub = divmod(rank-pair_count(a), pair_count(a-2))
    h, o = divmod(code, a*(a-1))
    first = list(combinations(sorted(u), 2))[h]
    other = list(permutations(sorted(set(range(n))-u), 2))[o]
    record = unrank_partners(u-set(first), sub)
    record.extend(tuple(sorted(pair)) for pair in zip(first, other))
    return tuple(sorted(record))


def tiny():
    n, a = 8, 4
    ms = list(matchings(range(n)))
    sets = [set(u) for u in combinations(range(n), a)]
    assert (len(ms), len(sets)) == (105, 70)
    hits = Counter()
    for u in sets:
        ranks, hist = Counter(), Counter()
        for m in ms:
            record = tuple((i, j) for i, j in m if i in u or j in u)
            crossing = sum((i in u) != (j in u) for i, j in record)
            hist[crossing] += 1
            if crossing <= 2:
                hits[m] += 1
                rank = encode(n, u, record)
                assert decode(n, u, rank) == record
                ranks[rank] += 1
        assert hist == {0: 9, 2: 72, 4: 24}
        assert ranks == {j: (3 if j < 3 else 1) for j in range(75)}
    assert len(hits) == 105 and set(hits.values()) == {54}
    assert 105*Q(16, 70)**16 < 1 < 105*Q(64, 70)**16
    print("8 vertices: 105 matchings, 70 halves, hits per matching 54, ranks 75 per half")


def bits(n):
    return 2*((n**(n//8)).bit_length()-1)


def ranges():
    previous = Q(1)
    for j in range(1, 257):
        now = Q(4**j*comb(2*j, j), comb(4*j, 2*j))
        assert now / previous == 1 + Q(1, (4*j-3)*(4*j-1))
        assert 1 <= now < 2
        previous = now
    assert 4*(1+32*64**3)*Q(3, 4)**64 < Q(34, 100)
    assert Q(3, 4)*Q(65, 64)**3 < 1
    for n in range(8, 1025, 8):
        a, total = n//2, bits(n)
        p0 = Q(pair_count(a)**2, pair_count(n))
        p2 = Q(2*comb(a, 2)**2*pair_count(a-2)**2, pair_count(n))
        assert p0 == Q(comb(a, a//2), comb(n, a))
        assert 2**a * p0 >= 1 and p2/p0 == n*n//8
        need = record_count(a)
        assert need == pair_count(a)*(1+a*a*(a-1)//2)
        assert (need <= 1 << (total-a)) == (n >= 176)
        if n in (8, 160, 168, 176, 184, 192, 256, 512, 1024):
            print("n, early bits, late bits, required", n, a, total-a, (need-1).bit_length())


def boundary(n):
    """Test both joining cases and bit splits at each possible earlier cut."""
    a, total = n//2, bits(n)
    u = set(range(0, n, 2))
    length = total-a
    ranks = [0, pair_count(a)-1, pair_count(a), pair_count(a)+1,
             record_count(a)//2, record_count(a)-1]
    for rank in ranks:
        record = decode(n, u, rank)
        assert encode(n, u, record) == rank
        used = {i for edge in record for i in edge}
        assert u <= used and len(used) == 2*len(record)
        assert len(used-u) in (0, 2)
        for s in range(a, total+1):
            # Use the maximum allowed half index. Leading zeroes are implicit.
            hi, lo = divmod(rank, 1 << (total-s))
            first = ((2**a-1) << (s-a)) + hi
            assert first < 2**s and lo < 2**(total-s)
            half_index, hi2 = divmod(first, 1 << (s-a))
            assert half_index == 2**a-1 and (hi2 << (total-s)) + lo == rank
    print("round trips at", n, "for", len(ranks), "ranks and", length+1, "splits")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    tiny()
    ranges()
    for size in (176, 192, 256, 512):
        boundary(size)
