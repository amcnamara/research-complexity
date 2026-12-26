"""Finite controls for positive local maps. No physical circuit is assumed."""
from collections import Counter
from itertools import combinations, combinations_with_replacement
from math import comb


def set_bits(mask):
    while mask:
        bit = mask & -mask
        yield bit
        mask -= bit


def monotone_tables(n):
    """Truth tables indexed by old subsets. Omit the two constants."""
    for table in range(1, (1 << (1 << n)) - 1):
        row = tuple((table >> i) & 1 for i in range(1 << n))
        if all(row[i ^ b] <= row[i] for i in range(1 << n) for b in set_bits(i)):
            supp = sum(1 << j for j in range(n)
                       if any(row[i] != row[i | (1 << j)] for i in range(1 << n)))
            yield row, supp


def maps():
    n = 3
    top = (1 << n)-1
    tabs = list(monotone_tables(n))
    assert len(tabs) == 18
    stats = Counter()
    for indices in combinations_with_replacement(range(len(tabs)), 2*n):
        fs, masks = zip(*(tabs[j] for j in indices))
        stats["multisets"] += 1
        weights = [sum(bits) for bits in zip(*fs)]
        a = max(m.bit_count() for m in masks)
        for b in range(1, n):
            if len({weights[x] for x in range(top+1) if x.bit_count() == b}) == 1:
                for y in range(top+1):
                    if y.bit_count() == b-1:
                        gains = [weights[y | e]-weights[y] for e in set_bits(top ^ y)]
                        assert len(set(gains)) == 1 and sum(gains) <= a*(2*n-weights[y])
                        stats["slice rows"] += 1
        if weights != [2*i.bit_count() for i in range(top+1)]:
            continue
        stats["conserving"] += 1
        out = [sum(bit << j for j, bit in enumerate(bits)) for bits in zip(*fs)]
        raw = all(any(mask == e for mask in masks) for e in set_bits(top))
        stats["all raw"] += raw
        for e in set_bits(top):
            assert sum(bool(mask & e) for mask in masks) <= (1 << a)
            if raw:
                assert sum(bool(mask & e) for mask in masks) <= 1+(1 << (a-1))
            cert = out[top] ^ out[top ^ e]
            assert cert.bit_count() == 2
            for x in range(top+1):
                if not (x & e):
                    assert not (out[x] & cert)
                    continue
                cut = x ^ e
                lost = out[x] ^ out[cut]
                assert lost.bit_count() == 2
                # All high noncertifying links at once, a maximal test.
                tested = out[x] & ~cert
                added = 0
                for link in set_bits(lost & tested):
                    added |= masks[link.bit_length()-1] & ~e
                assert added.bit_count() <= 2*(a-1)
                assert not (tested & ~out[cut | added])
                stats["repairs"] += 1
    return dict(stats)


def tree(x, a):
    """A fresh coordinate for every internal node, starting with bit 0."""
    layer = [x & 1]
    cursor = 1
    for _ in range(a-1):
        new = []
        for bit in layer:
            other = x >> cursor & 1
            cursor += 1
            new.extend([bit & other, bit | other])
        layer = new
    assert cursor == len(layer)
    return sum(bit << j for j, bit in enumerate(layer))


def sharp():
    tested = 0
    for a in range(1, 6):
        n = 1 << (a-1)
        support = [0]*n
        values = [tree(x, a) for x in range(1 << n)]
        for x, value in enumerate(values):
            assert x.bit_count() == value.bit_count()
            for b in set_bits(x):
                lost = value ^ values[x ^ b]
                assert lost.bit_count() == 1
                support[lost.bit_length()-1] |= b
            tested += 1
        assert all(s.bit_count() == a and s & 1 for s in support)
        assert 2*len(support) == 1 << a
    return tested


def patterns():
    # Positive clauses on six fillers, including singleton constraints.
    n = 6
    pool = range(1, 1 << n)
    clauses = [x for x in pool if x.bit_count() <= 2]
    cases = 0
    for length in range(1, 5):
        for family in combinations(clauses, length):
            a = max(e.bit_count() for e in family)
            by_size = Counter(x.bit_count() for x in pool if all(x & e for e in family))
            for t in range(1, min(by_size)+1):
                for s in range(t, n+1):
                    assert by_size[s] <= a**t * comb(n-t, s-t)
                    cases += 1
    return cases


def capacity():
    cases = 0
    for v in range(1024, 20001):
        k, m, debit = (v+1)//2, v//3, v//1024
        pool = (v-k-2*debit)*(k-2-debit)-m*m//4
        n, core = comb(v, 2), comb(k, 2)
        assert 32*((n+2)//3-core) >= v*v
        assert 128*(pool-(2*n//3-core)) >= v*v
        cases += 1
    return cases


if __name__ == "__main__":
    print(maps())
    print("tree words", sharp())
    print("pattern counts", patterns())
    print("capacity cases", capacity())
