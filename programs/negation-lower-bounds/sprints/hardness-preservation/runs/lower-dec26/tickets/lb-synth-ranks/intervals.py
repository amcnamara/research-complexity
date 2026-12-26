"""Sharp sign bookkeeping, interval localization, and uneven atom tests."""
from itertools import product
from fractions import Fraction as F
from random import Random


def alternating():
    total = sharp = 0
    for u in range(4):
        # A test may have unrelated probabilities at all successive laws.
        for e in product(range(5), repeat=2*u+2):
            gap = max([0]+[x-y for x, y in zip(e, e[1:])])
            net = sum(e[::2]) - sum(e[1::2])
            assert net <= (u+1)*gap
            assert -net <= 4+u*gap
            sharp += -net == 4+u*gap
            total += 1
    for u in range(100):
        # At this common error the signed criterion can just hold.
        err = F(1, (u+1)**2+u*u)
        assert (u+1)*err + u*(1+u*err)/(u+1) == 1
    return total, sharp


def conditional():
    count = 0
    # Units of one global gap. Both interval discrepancies cost two units.
    for k in range(16, 65):
        for p in (k, k+1, k+2):
            for q in range(p-2, p+3):
                for a in range(p+1):
                    for b in range(max(a-2, 0), min(a+2, q)+1):
                        assert k*abs(a*q-b*p) <= 4*p*q
                        count += 1
    return count


def partition():
    rng = Random(20261226)
    count = kept = overshoot = 0
    for k in (16, 32, 64):
        for _ in range(500):
            m = rng.randrange(2*k, 40*k)
            atoms = [rng.randrange(3) for _ in range(m+1)]
            total = sum(atoms)
            if total < 2*k:
                continue
            # Include zero runs and sharp two-unit atoms.
            lengths, mass, start = [], 0, 0
            for i, a in enumerate(atoms):
                mass += a
                if mass >= k:
                    assert k <= mass <= k+2
                    overshoot += mass > k
                    lengths.append(i+1-start)
                    mass, start = 0, i+1
            assert mass < k and 2*(k+2)*len(lengths) >= total
            short = sum(total*d <= 4*(k+2)*(m+1) for d in lengths)
            assert 2*short >= len(lengths)
            count += 1
            kept += short
    return count, kept, overshoot


if __name__ == "__main__":
    print("profiles, sharp reverse bounds", alternating())
    print("conditional tests", conditional())
    print("partitions, short intervals, overshoots", partition())
