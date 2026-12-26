"""Exact count checks of the upper construction in transition.md."""
from collections import Counter
from fractions import Fraction
from math import ceil, comb

S = {0, 1, 2, 4}
stats = Counter()


def keep(count, length, n):
    return (2*count-length)**2 <= 64*n


def base(n):
    """Keep the original cell masses and the envelopes separately."""
    mass = [Fraction() for _ in range(8)]
    ratio = [Fraction() for _ in range(8)]
    by_count = [comb(n, i) for i in range(n+1)]
    # Number of words at each combined count and parity vector.
    rows = Counter({(0, 0): 1})
    for j in (1, 2, 4):
        nxt = Counter()
        for (k, cell), w in rows.items():
            for i, h in enumerate(by_count):
                nxt[k+i, cell+(i % 2)*j] += w*h
        rows = nxt
    for form in (1, 2, 4, 7):
        bit = [(c & form).bit_count() % 2 for c in range(8)]
        desired = int(form == 7)
        plane = [i for i in range(8) if bit[i] == desired]
        shifts = [i for i in range(8) if not bit[i]]
        assert len(plane) == len(shifts) == 4
        assert len(set(plane) & S) == 3
        if form == 7:
            retained = [sum(w for (k, label), w in rows.items()
                            if c == label and keep(k, 3*n, n)) if c in plane else 0
                        for c in range(8)]
        else:
            even = sum(by_count[i] for i in range(0, n+1, 2) if keep(i, n, n))
            retained = [even * (1 << (2*n-2)) if c in plane else 0 for c in range(8)]
        full = 1 << (3*n-1)
        assert sum(retained) == sum(comb(form.bit_count()*n, k)
                                    for k in range(desired, form.bit_count()*n+1, 2)
                                    if keep(k, form.bit_count()*n, n)) * (
                                        1 << ((3-form.bit_count())*n))
        retained_rate = Fraction(sum(retained), full)
        assert Fraction(9, 10) <= retained_rate <= 1
        stats["planes losing positive mass"] += int(retained_rate < 1)
        for c in range(8):
            rotated = Fraction(sum(retained[c ^ v] for v in shifts), 4*sum(retained))
            assert rotated == Fraction(int(c in plane), 4)
            mass[c] += rotated/4
            if c in plane:
                ratio[c] += 1/(4*retained_rate)
        stats["plane windows"] += 1
    assert mass == [Fraction(3 if i in S else 1, 16) for i in range(8)]
    assert all(ratio[i] <= Fraction(5, 6) for i in S)
    return mass, ratio


def fibers(n):
    # The two pairs use different count statistics. Every fiber in
    # one pair is disjoint from every fiber in the other.
    sizes = []
    for x in range(0, n+1, 2):
        if not keep(x, n, n):
            continue
        for y in range(0, n+1, 2):
            if keep(y, n, n):
                sizes.append(comb(n, x)*comb(n, y)*(1 << n))
        for y in range(1, 2*n+1, 2):
            if keep(y, 2*n, n):
                sizes.append(comb(n, x)*comb(2*n, y))
    assert 1 << (3*n-2) <= sum(sizes) <= 1 << (3*n-1)
    return sorted(sizes, reverse=True)


def main():
    if not __debug__:
        raise RuntimeError("Use assertions")
    for n in (32, 33, 51, 64, 65, 96, 128, 201):
        mass, envelope = base(n)
        sizes = fibers(n)
        for delta in (Fraction(), Fraction(1, 64*n), Fraction(1, 4*n),
                      Fraction(1, 512), Fraction(1, 256), Fraction(1, 128)):
            eps = Fraction(1, 4)-delta
            w = 4*delta+Fraction(1, n)
            assert 0 < w <= Fraction(1, 16)
            k = ceil(12*w*len(sizes))
            assert 1 <= k <= len(sizes)
            prob = Fraction(sum(sizes[:k]), 1 << (3*n-1))
            assert prob >= 6*w
            assert all((1-w)*envelope[c]+w/prob <= 1 for c in S)
            # The density comparison leaves positive excess only outside S.
            distance = (1-w)*sum(mass[i] for i in range(8) if i not in S)
            assert distance+Fraction(1, 4*n) == eps
            stats["lists at exact budget"] += 1
    for key in sorted(stats):
        print(f"{key} = {stats[key]}")


if __name__ == "__main__":
    main()
