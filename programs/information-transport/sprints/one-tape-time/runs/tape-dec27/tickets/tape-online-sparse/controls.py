"""Finite checks of shared entries, certificates and padding. No oracle search."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import ceil, floor, prod


def sharing(stats):
    # Three different two-versus-two splits. At each split choose which
    # projection a single common representative must supply.
    rare = {0, 1, 6, 10, 15}
    words = range(16)
    cuts = [3, 5, 9]
    for rep, sides, replies in product(rare, product(range(2), repeat=3),
                                      product(range(2), repeat=3)):
        choices = []
        for cut, side, reply in zip(cuts, sides, replies):
            mask = cut if not side else 15 ^ cut
            members = [v for v in words if (v in rare) == reply and
                       (v ^ rep) & mask == 0]
            choices.append(members)
            for a, b in product(members, repeat=2):
                assert (((a & cut) | (b & ~cut)) in rare) == reply
        # Every coordinatewise donor pair works at once.
        pairs = prod(len(c) ** 2 for c in choices)
        stats['pointer groups'] += pairs > 0
        stats['ordered triples of donor pairs'] += pairs
        if not any(replies):
            stats['all common pairs'] += pairs
    # Negative control. With only the word zero rare, omitting which
    # side pointed to it pools two common entries that paste to zero.
    cut = 12
    a, b = 3, 12
    assert a and b and (a & cut) | (b & ~cut) == 0


def block_labels(stats):
    # The restricted common-answer matrix is exactly identity. The rare
    # count is q(q-1), and a rectangle can keep at most one diagonal.
    for width in range(1, 6):
        q = 1 << width
        off = {(u, v) for u, v in product(range(q), repeat=2) if u != v}
        assert len(off) == q*(q-1)
        for u, v in product(range(q), repeat=2):
            assert ((u, v) in off) == (u != v)
            if u == v:
                # Either side of this common entry has q-1 rare completions.
                assert sum((u, x) in off for x in range(q)) == q-1
                assert sum((x, u) in off for x in range(q)) == q-1
            else:
                assert (v, u) in off
        stats['block pairs'] += q*q
    # On the format split a mismatched tag cannot be repaired by zeros.
    for j, other in product(range(3, 14), repeat=2):
        h = '1' * j + '0'
        tag = '1' * other + '0'
        assert h.startswith(tag) == (j == other)
        stats['header pairs'] += 1


def layouts(stats):
    # Count slots using interval endpoints. Never build the long paddings.
    for nu, beta in product([Fraction(1, 3), Fraction(1, 2), Fraction(2, 3)],
                            [Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)]):
        for n in range(2, 258):
            h = (n-1).bit_length()
            N = 1 << h
            j = ceil(beta*h/nu)
            if j < 4 or floor(nu*j) < 1:
                continue
            m = 1 << j
            b = 1 << (floor(nu*j)-1)
            assert b <= N and N % b == 0
            assert 2*b + j + 1 <= m
            assert (2*b)**nu.denominator <= m**nu.numerator
            if beta <= nu:
                assert m <= N
            count = extra = calls = 0
            for e in range(h):
                lag = 1 << e
                last = 0
                for start in range(0, N, b):
                    assert start == last
                    last = start+b
                    assert last+lag <= 2*N
                    width = max(0, min(b, n-lag-start))
                    count += width
                    extra += b-width
                    calls += 1
                assert last == N
            assert calls == h*(N//b)
            assert count == h*n-N+1
            assert count + extra == h*N
            stats['layouts'] += 1
            stats['blocks'] += calls
            stats['lag pairs'] += count
            stats['padded pairs'] += extra
            stats['stationary padding layouts'] += beta > nu


def stationary(stats):
    # At nu=1/2 use even log length j for an exact integer budget.
    groups = Counter()
    for n in range(1, 4097):
        j = 2
        while (1 << j) < 3*n+1 or j*(1 << (j//2)) < 3*n+1:
            j += 2
        groups[j] += 1 << (2*n)
    for j, words in groups.items():
        assert words <= 1 << (j*(1 << (j//2)))
    stats['stationary lengths'] = len(groups)
    # A terminator at the start of a three-symbol block fixes the pair count.
    codes = [''.join('1'+a+b for a, b in zip(bits[::2], bits[1::2]))+'0'
             for n in range(5) for bits in product('01', repeat=2*n)]
    assert len(set(codes)) == len(codes)
    for x, y in product(codes, repeat=2):
        assert (x+'0'*30).startswith(y) == (x == y)
        stats['prefix pairs'] += 1


if __name__ == '__main__':
    counts = Counter()
    for check in (sharing, block_labels, layouts, stationary):
        check(counts)
    for name, count in sorted(counts.items()):
        print(name, count)
