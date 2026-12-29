"""Finite exact checks for the common selector and unequal sampling prices."""
from fractions import Fraction as F
from itertools import product


def charge_checks():
    count = informative = 0
    for M in range(1, 7):
        options = [(b, h, d) for b in range(1, M + 1)
                   for h in range(b, M + 1) for d in (-1, 0, 1)]
        for left, right in product(options, repeat=2):
            b, h, d = left
            c, g, e = right
            for a in range(1, 4):
                # a/4 and (4-a)/4 are the two unmodified probabilities.
                if a*c*(M*d-(h-b)*d*d)+(4-a)*b*(M*e-(g-c)*e*e) < 4*b*c:
                    continue
                cost = F(a, 4*b*h) + F(4-a, 4*c*g)
                p = F(a, 4*b*h)/cost
                mean = p*h*d + (1-p)*g*e
                second = p*h*h*d*d + (1-p)*g*g*e*e
                assert 1 <= M*cost*mean
                assert second <= M*mean
                assert (p*b*h + (1-p)*c*g)*cost == 1
                count += 1
                informative += int(b*h != c*g and min(d, e) < 0)
    return count, informative


def readout_checks():
    tests = 0
    for a, b, q, w in product(range(10), range(10), range(-10, 11), range(1, 6)):
        index = b // w
        # The comparator on a may have a constant answer.
        bit = int(a >= q + (index+1)*w)
        if a-b <= q:
            assert not bit
        if a-b >= q+w:
            assert bit
        for j in range(11):
            odd = index > j or (index >= j and a >= q + (j+1)*w)
            assert odd == (2*index+bit >= 2*j+1)
        for t, minus, plus in product(range(3), range(2), range(2)):
            high = max(2*t+minus+2*index,
                       min(2*t+plus+2*index, 2*index+bit+2*t))
            assert high == 2*(t+index)+(minus or (plus and bit))
            tests += 1
    return tests


if __name__ == "__main__":
    total, signed = charge_checks()
    print(total, "admissible mixtures,", signed, "unequal with a loss,",
          readout_checks(), "selector cases")
