"""Finite author checks of the numerical corner proof. Pure standard library."""
from collections import Counter
from fractions import Fraction
from itertools import product


def signs(m):
    return product((-1, 1), repeat=m*m)


def check_tilts():
    """Every nonempty Boolean row factor at m=2, including rare ones."""
    hs = tuple(signs(2))
    lower = {}
    for k in range(1, 17):
        # 2 ln(16/k) = 4 atanh(t), bounded from below by a finite sum.
        t = Fraction(16-k, 16+k)
        lower[k] = 4*sum(t**a/a for a in range(1, 16, 2))
    for mask in range(1, 1 << len(hs)):
        k = mask.bit_count()
        total = sum(sum(h[a] for i, h in enumerate(hs) if mask >> i & 1)**2
                    for a in range(4))
        assert total <= k*k*lower[k]
    return (1 << len(hs))-1


def check_moments(m):
    """All signs and both orientations. Check the entire first moment matrix."""
    words = [(0,)+z for z in product(range(2), repeat=m-1)]
    count = 0
    for right, q, y, flip in product(range(2), words, words, range(m)):
        # Index zero denotes no change.
        x = [bit ^ int(i == flip and i > 0) for i, bit in enumerate(q)]
        delta = [b-c for b, c in zip(x, q)]
        reading = [(y[a]*delta[b] if right else delta[a]*y[b])
                   for a, b in product(range(m), repeat=2)]
        total = 0
        first = [0]*(m*m)
        for h in signs(m):
            price = m*sum(map(abs, delta)) + sum(a*b for a, b in zip(h, reading))
            assert (0 < price <= 2*m) if flip else price == 0
            total += price
            for i, val in enumerate(h):
                first[i] += price*val
            count += 1
        assert total == (1 << (m*m))*m*int(flip > 0)
        assert first == [v*(1 << (m*m)) for v in reading]
    return count


def support_laws(m):
    """A physical support has either two nonempty bank projections or two empty."""
    n = m-1
    words = 1 << n
    for left, right in product(range(1 << words), repeat=2):
        if bool(left) != bool(right):
            continue
        # This pair is realizable by the Cartesian product of the projections.
        yield Counter((mask >> q & 1,
                       tuple(mask >> (q ^ (1 << a)) & 1 for a in range(n)))
                      for mask in (left, right) for q in range(words))


def check_labels(m):
    """All pairs of support projections on two labels, common physical axes."""
    laws = list(support_laws(m))
    count = 0
    for s, t in product(laws, repeat=2):
        den = sum(s.values())*sum(t.values())
        moments = [0]*(m-1)
        adaptive = 0
        for (hit, x), f in s.items():
            for (other, y), g in t.items():
                if hit or other:
                    adaptive += f*g
                    continue
                powers = [1 << (a+b) for a, b in zip(x, y)]
                for a, power in enumerate(powers):
                    moments[a] += f*g*power
                adaptive += f*g*max(powers)
        assert max(moments) <= den
        assert adaptive <= m*den
        count += 1
    return count


def check_rounding(n):
    """Exact collision test and fourth moments with rounding ties."""
    count = 0
    for v in product((-3, -1, 0, 1, 3), repeat=n):
        # v in units of 1/64. Round 16 times the inner product to nearest.
        by_key = {}
        moment = 0
        for eps in product((-1, 1), repeat=n):
            a = sum(u*b for u, b in zip(v, eps))
            k = (a+2)//4
            assert 2*abs(k) <= abs(a)
            by_key.setdefault(k, []).append(a)
            moment += a**4
            count += 1
        assert all(max(l)-min(l) <= 4 for l in by_key.values())
        assert moment == (1 << n)*(3*sum(u*u for u in v)**2 - 2*sum(u**4 for u in v))
    return count


if __name__ == "__main__":
    print("Boolean tilts:", check_tilts())
    print("prices:", sum(check_moments(m) for m in (2, 3)))
    print("pairs of support projections:", sum(check_labels(m) for m in (2, 3)))
    print("directions and signs:", sum(check_rounding(n) for n in range(1, 6)))
