"""Exact checks of unsigned block construction and conditional carries."""
from fractions import Fraction as Q
from math import comb, factorial
from random import Random


def blocks(r, s, pairs):
    k = 3*r
    classes = [comb(s, 2), s*(k-s), comb(k-s, 2)]
    coeff = [(r-1)*(r-2), 2-r, 2]
    power = 4**(pairs+1)
    repeat = (4**pairs-1)//3
    width = 2*pairs+2+6*k.bit_length()
    baselines = []
    for complement in (False, True):
        block = []
        for n in classes:
            j = (-n) % 3
            digits = [2]*j + [1]*(n-j)
            if complement:
                digits = [3-x for x in digits]
            total = sum(digits)
            assert total % 3 == 0
            low, extra = divmod(4*total//3, n)
            values = [4*q*repeat + low+(i < extra) for i, q in enumerate(digits)]
            assert sum(values) == power*total//3
            block.append(values)
        score = sum(a*sum(v) for a, v in zip(coeff, block)) // power
        assert score > 0
        x = (score+r-3)//(r-2)
        if ((r-2)*x-score) % 2:
            x += 1
        y, rem = divmod((r-2)*x-score, 2)
        assert rem == 0 and y >= 0
        block[1][0] += x*power
        block[2][0] += y*power
        assert sum(a*sum(v) for a, v in zip(coeff, block)) == 0
        assert all(0 <= a < 2**width for part in block for a in part)
        baselines.append([x for part in block for x in part])
    for x, y in zip(*baselines):
        assert all({(x >> i) & 3, (y >> i) & 3} == {1, 2}
                   for i in range(2, 2*pairs+1, 2))
    return len(baselines[0])*pairs


def errors(expected):
    part = expected % 1
    return {e: p for e, p in ((-part, 1-part), (1-part, part)) if p}


def carry(n, pairs, seed):
    rng = Random(seed)
    # The two neighboring totals have the indicated probabilities under
    # the common-offset construction in views.py. Track the carry distribution.
    law = {Q(): Q(1)}
    for _ in range(pairs):
        old_upper = [rng.randrange(2) for _ in range(n)]
        low = [Q(1, 2)+Q(rng.randrange(-3, 4), 24) for _ in range(n)]
        high = [Q(1, 4)+Q(bit, 2)+Q(rng.randrange(-3, 4), 24) for bit in old_upper]
        out = {}
        for previous, p in law.items():
            for y, py in errors(sum(high)).items():
                correction = -(4*previous + 2*y)/n
                assert all(0 <= x+correction <= 1 for x in low)
                for x, px in errors(sum(low)+n*correction).items():
                    new = 4*previous + 2*y + n*correction+x
                    assert abs(new) <= 1
                    out[new] = out.get(new, Q())+p*py*px
        assert sum(out.values()) == 1 and sum(x*p for x,p in out.items()) == 0
        law = out


if __name__ == "__main__":
    print("Paired orientations", sum(blocks(16, s, b)
                                    for s in (16, 22, 30) for b in (5, 20)))
    for i in range(12):
        carry(48+7*i, 32, i)
    print("Carry steps", 12*32)
    for r in (16, 32, 64):
        k = 3*r
        d = comb(k, 2)
        q = d*d.bit_length()
        assert factorial(d).bit_length() <= q
        w = 16*q + 2 + 6*k.bit_length()
        end = k + 2 + 64*d*w
        t = end + 3*q
        assert t+k+2 < d*d*k*(d-1)
        assert 513*d < 2**q and 2*r*r*2**r < 2**q
    print("Field budgets", 3)
