"""Integer checks for scatter.md and finite labelled placements.

All bits in these tests describe addresses, block ownership or parameters.
The code neither computes nor queries the circuit complexity of a word.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product


def ceiling(a, b):
    return (a+b-1)//b


def parameters():
    # Normalize by s=2^h. Take m=2^(h/2). All calculations below avoid
    # constructing even m, let alone a table of length M=2^m.
    for h in (1 << j for j in (18, 20, 22, 26, 30, 40)):
        e = h.bit_length()
        d = h-30*e
        B = ceiling(9*h, 8)
        scale = 1 << (3*e)                        # s/R
        G = ceiling(scale*(h+e), B)
        a = h//2-16                               # log A
        b = h-3*e-a                               # log(R/A)
        k = b+(G-1).bit_length()
        p = h//4
        assert 0 < a and 0 < b and 0 < d < B and e >= 19
        assert scale*(h+e) <= G*B < scale*(h+e)+B
        # t <= 2^(a+ceil(log B)). Union bound t^2*2^(k-m) < 1/2.
        log_t = a+(B-1).bit_length()
        assert (2*log_t+k+1).bit_length() < h//2
        # 2^d/R = 2^(-27e). Fewer than 4G^2 B^2 logical supports.
        library = Fraction(4*G**2*B**3, 1 << (30*e))
        match = Fraction(B, p*(1 << 16))           # t*m/p divided by s
        # Other decoding work is below R. This checks an upper bound of
        # 16*m*2^p + 8*h*t + 8*h*G*B by bounding each term by R/4.
        assert 4+h//2+p <= h-3*e-2
        assert (8*h).bit_length()+log_t <= h-3*e-2
        assert (8*h*G*B).bit_length() <= h-3*e-2
        overhead = library+match+Fraction(2*h+4, scale)  # includes rows, masks
        # T >= N/16. No unknown asymptotic constant enters this check.
        payload = Fraction(G*(16*B-(B-d)), 16*d*scale)
        assert payload+overhead < 1
        # With T <= N/16+1 and R>=16, bound (9) divided by U from above.
        loss = Fraction(B-d+3+2*(B+1).bit_length(), B)+Fraction(1, 16)+Fraction(1, 16*G)
        assert Fraction(1, 4)-loss > Fraction(1, 16)
        # theta^t <= 2^(-t/64). The factor 2Z 2^A costs <= t/128.
        assert 2 * 6144**16 < 6561**16
        assert (1+k).bit_length() <= a and B >= 256
        print("h", h, "gate fraction below", ceiling((payload+overhead)*10**6, 1),
              "millionths, rectangle exponent above U/16")


def histogram(labels, subset, width, shift=True):
    # M=8, k=1. Each label has a two-bit high address and a low shift.
    rows = []
    for z in (0, 1):
        addresses = [v ^ z if shift else (v & ~1) | z for v in labels]
        colors = [int(y in subset) for y in addresses]
        rows.append([sum(colors[i:i+width]) for i in range(0, len(colors), width)])
    return rows


def minority(rows, width):
    return sum(min(h, width-h) for counts in rows for h in counts)


def audit():
    slots = 4
    words = list(product(range(8), repeat=slots))
    injective = {x for x in words if len({i >> 1 for i in x}) == slots}
    assert len(injective) == 24 * 2**slots
    for x in injective:
        assert len({i ^ z for i in x for z in (0, 1)}) == 8
    checks = events = trials = 0
    for width in (2, 4):
        orient = list(product((0, 1), repeat=slots//width))
        # Exact sums of scores over independent choices, including collisions.
        for n in (3, 4, 5):
            for chosen in combinations(range(8), n):
                subset = set(chosen)
                sums = Counter()
                poor = cond = 0
                for x in words:
                    rows = histogram(x, subset, width)
                    large = False
                    for z, row in enumerate(rows):
                        hits = [sum(a if t else width-a for a, t in zip(row, pattern))
                                for pattern in orient]
                        assert min(hits) == sum(min(a, width-a) for a in row)
                        for o, hit in enumerate(hits):
                            sums[z, o] += 6**hit * 9**(slots-hit)
                            large |= 4*hit <= slots
                    if 4*minority(rows, width) <= 2*slots:
                        assert large
                        poor += 1
                        cond += x in injective
                    events += 1
                for (z, o), total in sums.items():
                    wt = sum(orient[o])*width
                    assert total == (72-3*n)**wt * (72-3*(8-n))**(slots-wt)
                    assert total <= (8*8)**slots
                    trials += 1
                assert cond <= poor
                assert poor*6*9**3 <= 2*len(orient)*(8*8)**slots
                checks += 1
    print(checks, "split and width cases,", events, "draws,", trials, "moment checks")
    low = {0, 2, 4, 6}
    assert all(minority(histogram(x, low, 4, False), 4) == 0 for x in injective)
    counts = Counter(minority(histogram(x, low, 4), 4) for x in injective)
    assert counts == {0: 48, 2: 192, 4: 144}
    print("Low-bit control, total minority with shifts", sorted(counts.items()))


if __name__ == "__main__":
    parameters()
    audit()
