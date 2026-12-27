"""Finite position and cost checks for two clockwise passes per batch.

Slots hold intervals and payload widths. No padded bit array is needed
for the large schedules. Format and substitution checks use small words.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import ceil, floor


def layout(n, B, b, stats):
    h = (n-1).bit_length()
    N = 1 << h
    # One member of the family with nu = 1/2, for every dyadic width.
    j = 2*((b.bit_length()-1)+2)
    m = 1 << j
    headlen = j+3
    pad = m-headlen-2*b
    assert b == 1 << (j//2-2) and 0 <= pad
    k, q = N//b, h*(N//b)
    slots = [None]*B
    turns = called = appends = changes = 0
    selected = 0
    edges = set()
    mixed = False
    scans = 0
    for base in range(0, q, B):
        used = min(B, q-base)
        mixed |= base//k != (base+used-1)//k
        assert turns % B == 0 and all(v is None for v in slots)
        for second in (False, True):
            pos, lag = 0, None
            for r in range(used):
                assert turns % B == r
                if selected != r:
                    changes += 1
                selected = r
                e, block = divmod(base+r, k)
                if e != lag:
                    # Complete the prior scan and return before changing lag.
                    assert pos <= 2*N
                    scans += 1
                    pos, lag = 0, e
                begin = block*b + ((1 << e) if second else 0)
                assert pos <= begin and begin+b <= 2*N
                pos = begin+b
                if not second:
                    assert slots[r] is None
                    slots[r] = (base+r, begin, headlen+b)
                    appends += headlen+b
                else:
                    token, src, written = slots[r]
                    assert token == base+r and written+b+pad == m
                    appends += b+pad
                    called += 1
                    for off in range(b):
                        t, i = src+off, begin+off
                        assert i-t == 1 << e
                        if i < n:
                            assert (t, i) not in edges
                            edges.add((t, i))
                        else:
                            stats['zero lanes'] += 1
                    slots[r] = None
                if r+1 < used:
                    turns += 1
            if not second or base+used < q:
                turns += B-used+1  # all remaining steps through slot zero
    assert all(v is None for v in slots)
    assert called == q and appends == q*m
    assert scans <= 2*((q+B-1)//B + h-1)
    assert len(edges) == sum(n-(1 << e) for e in range(h))
    a = (q-1) % B + 1
    assert turns == 2*(q-a)+B+a-1
    assert q <= turns+1-B < 2*q and changes < 2*q
    stats['layouts'] += 1
    stats['partial final batches'] += a < B
    stats['single batch'] += q <= B
    stats['layouts mixing lags'] += mixed
    stats['submissions'] += q
    stats['lag edges'] += len(edges)
    stats['rotations'] += turns
    stats['index changes'] += changes
    stats['full scan distance'] += 4*N*scans
    stats['appends'] += appends


def word(j, tag, u, v):
    prefix = '1'*j+'0'+tag+u+v
    return prefix.ljust(1 << j, '0')


def parse(y):
    if not y or len(y) & (len(y)-1):
        return False
    j = len(y).bit_length()-1
    if j < 4 or not y.startswith('1'*j+'0'):
        return False
    b = 1 << (j//2-2)
    tag, payload = y[j+1:j+3], y[j+3:]
    if '1' in payload[2*b:] or len(payload) < 2*b:
        return False
    u, v = payload[:b], payload[b:2*b]
    return {'00': u == v, '01': u != v,
            '10': sum(x == z == '1' for x, z in zip(u, v)) % 2 == 1}.get(tag, False)


def formats(stats):
    for j in range(4, 10):
        b = 1 << (j//2-2)
        strings = [format(i, f'0{b}b') for i in range(1 << b)]
        count = 0
        for u, v in product(strings, repeat=2):
            # If the control fixes the layout, either equality check
            # passes exactly for the true source payload.
            assert parse(word(j, '00', u, v)) == (u == v)
            assert (not parse(word(j, '01', u, v))) == (u == v)
            for tag in ('00', '01', '10', '11'):
                y = word(j, tag, u, v)
                count += parse(y)
                assert not parse(y[:-1]) and not parse(y+'0')
                assert not parse(y+'0'*len(y))  # next power but wrong header
                assert not parse(y[:-1]+'1')
                stats['format cases'] += 1
            stats['copy comparisons'] += 1
        assert count == (1 << (2*b)) + ((1 << b)-1)*(1 << (b-1))
        assert count <= 1 << (1 << (j//2))
    # A fake length is a common answer. The fixed schedule is necessary.
    assert not parse(word(4, '01', '0', '1')[:-1])


def schedules(stats):
    powers = [Fraction(i, 8) for i in range(1, 8)]
    for alpha, nu in product(powers, repeat=2):
        gamma = 1-nu+alpha*nu
        E = 2-nu-alpha*(1-nu)
        assert E == gamma+(1-gamma)/nu
        for rho in powers+[1-nu, gamma, Fraction(1)]:
            target = max(E, min(2-nu, rho+(1-rho)/nu))
            if rho <= 1-nu:
                assert target == 2-nu
                continue
            eta = min(rho, gamma)
            power = (1-eta)/nu
            assert 1+eta-alpha <= target == eta+power
            for h in (16, 63, 128, 255, 512, 1023):
                j = ceil(power*h)+ceil((h.bit_length()+6)/nu)
                d = floor(nu*j)-2
                if d > h:  # finite small-length exception
                    continue
                q = h << (h-d)
                # Compare against the smallest n having this value of h.
                n = (1 << (h-1))+1
                assert (4*q)**eta.denominator <= n**eta.numerator
                assert (1 << j) >= j+3+(2 << d)
                stats['rational schedules'] += 1


if __name__ == '__main__':
    stats = Counter()
    for n in range(2, 65):
        for B in range(1, n+1):
            for e in range((n-1).bit_length()+1):
                layout(n, B, 1 << e, stats)
    formats(stats)
    schedules(stats)
    for name, value in sorted(stats.items()):
        print(name, value)
