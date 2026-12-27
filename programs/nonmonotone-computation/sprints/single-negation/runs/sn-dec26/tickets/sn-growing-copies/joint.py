"""Replay the grouping restriction, the exact integer scales and marker budgets."""
from collections import Counter
from itertools import product
from math import isqrt
from axes import bits, samples


def schedules(stats):
    for q in range(2, 49):
        for d in range(q*q+1):
            r = isqrt(d)+2
            z = r // 2
            u = r-z
            groups = (q+u-1)//u
            assert (r-2)**2 < d+1 <= (r-1)**2
            assert d//z <= 3*q
            assert groups*d*q*q <= 3*q**4
            stats["forward_scales"] += 1
        for K in (1, 2, 3, 7, 12):
            A = 8*K
            r = A*q
            d = (r-1)**2-1
            v = q*q
            J = 1 << v
            w = r*K*q
            g = A*K*q*q
            dl, dr = g, d+1-g-w
            assert r == 2+isqrt(d)
            assert g*v == A*K*q**4 and w == g and dr >= g
            assert 7*g <= d <= 8*g
            # Worst core length A*N <= A*J.
            minimum = A*J+r+2*g*(J-1)+dl+dr+2*w
            assert minimum <= 12*g*J and (minimum-1).bit_length() <= d
            stats["reverse_scales"] += 1


def forward(bank, stats):
    r, a, d = bank.r, bank.a, bank.d
    if d == 0:
        return
    z = r//2

    def step(anchor, live, chosen, gains):
        opts = bank.options(anchor, live)
        best = max(s for s, i, x in opts)
        if not gains and best <= a:
            return
        if anchor.bit_count()+best >= a+d:
            return
        if len(gains) < z:
            for s, i, x in opts:
                if s == best:
                    step(anchor | bank.single[i, x], live-{i},
                         {**chosen, i: x}, gains+[s])
            return
        assert best*z <= sum(gains[1:])+best <= d
        assert best <= 3*isqrt(d)
        stats["prefixes"] += 1
        for data in product(range(4), repeat=len(live)):
            blocks = dict(zip(sorted(live), data))
            actual = bank.table[tuple((chosen | blocks)[i] for i in range(r))]
            out = anchor
            marker = False
            for i, x in blocks.items():
                pattern = bank.single[i, x] & ~anchor
                if pattern.bit_count() > best:
                    assert x & 1
                    marker = True
                out |= pattern
            assert out & ~actual == 0
            expected = any(x & 1 for x in data)
            if marker:
                assert expected
                stats["full"] += 1
                continue
            stats["sparse"] += 1
            stats["strict_sparse"] += actual != out
            weight = out.bit_count()
            assert weight > a
            if weight > a+d:
                left = not bank.gate(bank.full ^ out, True)
                right = not left
            else:
                # Test the actual deletion lists via the exact retained weight.
                left = any(y.bit_count() == a and not (y & ~out)
                           and bank.gate(y, False) for y in range(bank.full+1))
                right = any(y.bit_count() == bank.b and not (y & out)
                            and bank.gate(y, True) for y in range(bank.full+1))
            assert left == expected and right != expected
    step(0, set(range(r)), {}, [])


# A compact instance of (14) with two groups of two different maps,
# each joint verifier demanding a witness bit that depends on both blocks.
R, LENGTH, W, G, J = 4, 8, 4, 2, 2
DL, DR = 2, 3
D = W+DL+DR-1
M = 1 << D
P = Q = (M-R-LENGTH)//2
A, B = P-DL, R+LENGTH-W+Q-DR
assert R == 2+isqrt(D) and A+B+1+D == M
assert min(P-DL, Q-DR) >= G*(J-1)+W
CORE = (1 << LENGTH)-1
MARKERS = ((1 << R)-1) << LENGTH
LEFT = ((1 << P)-1) << (LENGTH+R)
RIGHT = ((1 << Q)-1) << (LENGTH+R+P)
ALL = (1 << M)-1


def accepts(core, indices, negative):
    patterns = [(core >> (2*i)) & 3 for i in range(R)]
    if 3 in patterns:
        return False
    verified = []
    for j in range(2):
        x, y = patterns[2*j:2*j+2]
        answer = x == 1 or y == 2
        witness = (x == 2) ^ (y == 1)
        verified.append(answer != negative and indices[j] == witness)
    return all(verified) if negative else any(verified)


def auxiliary(i, indices, negative):
    length, deduction, extra, offset = ((Q, DR, W-i, LENGTH+R+P) if negative
                                        else (P, DL, i, LENGTH+R))
    filler = length-deduction-extra-G*(J-1)
    assert 0 <= filler <= length-G*J
    out = ((1 << filler)-1) << (G*J)
    for group, omitted in enumerate(indices):
        out |= (1 << (1-omitted)) << (group*J)
    return out << offset


def reverse(stats):
    yes, no = set(bits(MARKERS)), set()
    # Any short row satisfying the counts uses exactly the listed labels.
    for x in range(CORE+1):
        i = x.bit_count()
        if i > W:
            continue
        for inds in product(range(2), repeat=G):
            for negative in (False, True):
                if not accepts(x, inds, negative):
                    continue
                aux = auxiliary(i, inds, negative)
                if negative:
                    supp = MARKERS | (CORE ^ x) | aux
                    assert supp.bit_count() == B
                    no.add(supp)
                else:
                    supp = x | aux
                    assert supp.bit_count() == A
                    yes.add(supp)
    assert all(u & v for u in yes for v in no)
    stats["pairs"] = len(yes)*len(no)
    for raw in product(range(4), repeat=R):
        code = LEFT
        for j, x in enumerate(raw):
            y = x if j % 2 == 0 else ((x & 1) << 1) | (x >> 1)
            code |= y << (2*j)
            if y == 3:
                code |= 1 << (LENGTH+j)
        assert code & RIGHT == 0 and not code & ~ALL
        expected = any(x & 1 for x in raw)
        assert any(not i & ~code for i in yes) == expected
        assert any(not j & code for j in no) != expected
        stats["reverse_words"] += 1


if __name__ == "__main__":
    assert __debug__
    stats = Counter()
    schedules(stats)
    for bank in samples():
        forward(bank, stats)
    reverse(stats)
    print(dict(stats))
